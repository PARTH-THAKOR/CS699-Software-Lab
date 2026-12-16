#!/bin/zsh

echo "System Information Report" > system_info.txt
echo "Current date and time: $(date)" >> system_info.txt
echo "Current logged-in user: $(whoami)" >> system_info.txt
echo "Hostname $(hostname)" >> system_info.txt
echo "Current working directory: $(pwd)" >> system_info.txt
echo "Available disk space: $(df -h)" >> system_info.txt
echo "Available memory: $(free -h)" >> system_info.txt
echo "System uptime: $(uptime)" >> system_info.txt
