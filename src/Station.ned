package ex2;

simple Station
{
    parameters:
        string distribution = default("uniform");
        int maxMessages = default(1000);
    gates:
        input in;
        output out;
}