#!/bin/bash
echo "==============================="
echo "  TAX AUTOMATION SYSTEM v1.0"
echo "==============================="
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""
echo "Starting automation..."
python src/main.py
echo ""
echo "Press any key to exit..."
read -n 1