import unittest

from sentinel.application.services.network_monitor_service import NetworkMonitorService
from sentinel.domain.entities.network_interface_info import NetworkInterfaceInfo


class FakeNetworkCollector:
    def collect_interfaces(self):
        return [
            NetworkInterfaceInfo(
                name="Ethernet",
                ip_address="192.168.1.10",
                gateway="192.168.1.1",
                dns_servers=["8.8.8.8", "1.1.1.1"],
                mac_address="AA:BB:CC:DD:EE:FF",
                speed_mbps=1000,
                packets_sent=1200,
                packets_recv=1500,
                connections=20,
                open_ports=[80, 443],
            )
        ]


class NetworkMonitorServiceTests(unittest.TestCase):
    def test_list_interfaces_returns_collected_interfaces(self):
        service = NetworkMonitorService(FakeNetworkCollector())

        interfaces = service.list_interfaces()

        self.assertEqual(len(interfaces), 1)
        self.assertEqual(interfaces[0].name, "Ethernet")

    def test_search_interfaces_filters_by_name(self):
        service = NetworkMonitorService(FakeNetworkCollector())

        matches = service.search_interfaces("ether")

        self.assertEqual(len(matches), 1)


if __name__ == "__main__":
    unittest.main()
