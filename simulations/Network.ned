package ex2.simulations;
import ex2.Station;

network Network
{
    submodules:
        node[2]: Station;
    connections allowunconnected:
        node[0].out --> node[1].in;
}