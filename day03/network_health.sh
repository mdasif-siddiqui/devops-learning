#!/bin/bash

echo "======= NETWORK HEALTH REPORT ======="

echo "Date:"
date

echo "Hostname:"
hostname

echo "Network Interfaces:"
ip -br addr

echo "Routing Information:"
ip route

echo "Local Connectivity:"
ping -c 4 localhost


echo "===== REPORT COMPLETE ======="

