#include <omnetpp.h>

using namespace omnetpp;

class Station : public cSimpleModule
{
  private:
    cMessage *sendEvent = nullptr;
    cOutVector interArrivalVec;
    simtime_t lastArrival;
    long numReceived = 0;
    long numPacketsSent = 0;

  protected:
    virtual void initialize() override;
    virtual void handleMessage(cMessage *msg) override;
    virtual void finish() override;
    virtual ~Station() override;

    bool isSource() const;
    bool isSink() const;
    simtime_t randomInterval();
};

Define_Module(Station);

bool Station::isSource() const
{
    return getIndex() == 0;
}

bool Station::isSink() const
{
    return getIndex() == getVectorSize() - 1;
}

void Station::initialize()
{
    interArrivalVec.setName("interArrivalTime");
    lastArrival = -1;

    if (isSource()) {
        EV_INFO << getName() << " (index=" << getIndex() << ") acts as SOURCE\n";
        sendEvent = new cMessage("sendEvent");
        scheduleAt(simTime(), sendEvent);
    }
    else {
        EV_INFO << getName() << " (index=" << getIndex() << ") acts as SINK\n";
    }
}

void Station::handleMessage(cMessage *msg)
{
    if (isSource()) {
        if (msg == sendEvent) {
            cMessage *pkt = new cMessage("packet");
            numPacketsSent++;
            EV_INFO << getName() << ": generating packet at t=" << simTime() << "\n";
            send(pkt, "out");
            scheduleAt(simTime() + randomInterval(), sendEvent);
        }
        else {
            delete msg;
        }
        return;
    }

    if (isSink()) {
        simtime_t arrivalTime = simTime();
        if (numReceived > 0) {
            simtime_t interArrival = arrivalTime - lastArrival;
            interArrivalVec.record(interArrival);
        }
        lastArrival = arrivalTime;
        numReceived++;
        EV_INFO << getName() << ": received packet at t=" << arrivalTime << "\n";
        delete msg;
        if (numReceived >= par("maxMessages").intValue()) {
            endSimulation();
        }
        return;
    }
}

simtime_t Station::randomInterval()
{
    std::string dist = par("distribution").stringValue();
    if (dist == "uniform")
        return uniform(0, 2);
    if (dist == "exponential")
        return exponential(1);
    return 1;
}

void Station::finish()
{
    if (isSource()) {
        recordScalar("numberOfPacketsSent", numPacketsSent);
    }
    if (isSink()) {
        recordScalar("numberOfMessagesReceived", numReceived);
    }
}

Station::~Station()
{
    if (sendEvent != nullptr) {
        cancelAndDelete(sendEvent);
    }
}
