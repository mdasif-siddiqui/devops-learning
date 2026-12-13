#!/bin/bash

echo "===== SYSTEM HEALTH REPORT ====="

echo "Date and Time:"
date

echo ""
echo "System Uptime:"
uptime

echo ""
echo "Memory Usage:"
free -h

echo ""
echo "Disk Usage:"
df -h

echo ""
echo "===== REPORT COMPLETE ====="
