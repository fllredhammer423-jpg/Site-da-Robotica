#!/bin/bash
set -e

echo "Atualizando pacotes..."
sudo apt update

echo "Instalando Python, venv e sqlite..."
sudo apt install -y python3 python3-venv sqlite3

echo "Criando ambiente virtual..."
python3 -m venv venv

echo "Ativando ambiente virtual e instalando dependências..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "Pronto!"
echo "Para iniciar o site:"
echo "source venv/bin/activate"
echo "python app.py"
echo ""
echo "Depois abra no navegador:"
echo "http://IP_DA_RASPBERRY:5000"
echo ""
echo "Para descobrir o IP da Raspberry:"
echo "hostname -I"
