#!/bin/zsh

process_name=$1
echo "process report" > process_report.txt
if ps | awk '{print $4}' | grep -q "$process_name"
then
    echo "process $process_name is running" >> process_report.txt
    echo "PID of $process_name is: $(ps | awk -v p="$process_name" '$4 == p {print $1}')" >> process_report.txt
    echo "cpu usage of $process_name is: $(ps -o comm,%cpu | awk -v p="$process_name" '$1 == p {print $2}')" >> process_report.txt
    echo "memory usage of $process_name is: $(ps -o comm,%mem | awk -v p="$process_name" '$1 == p {print $2}')" >> process_report.txt
else
    echo "process $process_name is not running" >> process_report.txt
fi
