#!/bin/bash

echo "============================================================"
echo "OS SYSTEM INFORMATION"
echo "============================================================"

echo
echo "Hostname:"
hostname

echo
echo "Operating System:"
grep PRETTY_NAME /etc/os-release | cut -d '"' -f 2

echo
echo "Kernel Version:"
uname -r

echo
echo "CPU Information:"
echo "CPU Cores: $(nproc)"
echo "CPU Model: $(lscpu | grep 'Model name' | head -1 | cut -d ':' -f 2 | xargs)"

echo
echo "Memory Information:"
free -h

echo
echo "Disk Information:"
df -h /

echo
echo "System Uptime:"
uptime -p

echo
echo "Current Date and Time:"
date

echo
echo "============================================================"
