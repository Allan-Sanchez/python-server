#!/bin/bash
echo "========================================"
echo "  Monitor de Rendimiento del Sistema"
echo "========================================"
echo ""
echo "Instalando dependencias..."
pip install -r requirements.txt
echo ""
echo "Iniciando servidor..."
python3 app.py
