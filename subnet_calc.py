import ipaddress
import sys


def analyze_subnet(cidr_input: str) -> None:
  try:
    network = ipaddress.ip_network(cidr_input, strict=False)
  except ValueError as e:
    print(f"Error: Invalid CIDR notation -> {e}")
    return

  print("\n=== IPv4 Subnet Analysis ===")
  print(f"Input:            {cidr_input}")
  print(f"Network Address:  {network.network_address}")
  print(f"Broadcast:        {network.broadcast_address}")
  print(f"Subnet Mask:      {network.netmask}")
  print(f"Wildcard Mask:    {network.hostmask}")
  print(f"Prefix Length:    /{network.prefixlen}")
  print(f"Total Addresses:  {network.num_addresses}")

  if network.prefixlen < 31:
    hosts = list(network.hosts())
    print(f"Usable Hosts:     {len(hosts)}")
    print(f"Host Range:       {hosts[0]} - {hosts[-1]}")
  else:
    print("Usable Hosts:     Point-to-point / single host network")
  print("============================\n")


if __name__ == "__main__":
  if len(sys.argv) > 1:
    target = sys.argv[1]
  else:
    target = input("Enter IP/CIDR (e.g., 192.168.1.0/24): ").strip()
  analyze_subnet(target)
