#!/bin/bash

if python3 --version; then
	echo "Python installed"
else
	echo "Python will be installed"
	sudo apt install python3
fi

if pip3 --version; then
	echo "Pip installed"
else
	echo "Pip will be installed"
	sudo apt install python3-pip
fi

sudo apt install python3.12-venv
mkdir -p TP2-IDS
cd TP2-IDS

mkdir -p static static/css static/images templates .venv
touch -c app.py

python3 -m venv .venv

. .venv/bin/activate

pip3 install Flask

pip install Flask-Mail
