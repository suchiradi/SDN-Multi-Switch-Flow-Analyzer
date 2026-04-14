from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, ipv4

# Logger to print messages in terminal
log = core.getLogger()


def _handle_PacketIn(event):
    # This function is called whenever a switch sends a packet to controller
    packet = event.parsed  # Parsed packet from switch

    # If packet is not valid, ignore it
    if not packet.parsed:
        return

    # Extract IPv4 packet (if present)
    ip = packet.find('ipv4')

    # If it's an IP packet
    if ip:
        src = ip.srcip   # Source IP address
        dst = ip.dstip   # Destination IP address

        # BLOCK CONDITION
        # If packet is from h1 (10.0.0.1) to h3 (10.0.0.3)
        if str(src) == "10.0.0.1" and str(dst) == "10.0.0.3":
            log.info("Blocking traffic from %s to %s", src, dst)

            # Create a flow rule
            msg = of.ofp_flow_mod()

            # Match IPv4 packets
            msg.match.dl_type = 0x800

            # Match specific source and destination IP
            msg.match.nw_src = src
            msg.match.nw_dst = dst

            # No actions → DROP the packet
            event.connection.send(msg)

            # Stop further processing
            return

    # DEFAULT ACTION (ALLOW TRAFFIC)
    # Send packet to all ports (flooding)
    msg = of.ofp_packet_out()

    # Original packet data
    msg.data = event.ofp

    # Action: send to all ports
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

    # Send instruction to switch
    event.connection.send(msg)


def launch():
    # Register the PacketIn event handler
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)

    # Print message when controller starts
    log.info("Blocking controller loaded")