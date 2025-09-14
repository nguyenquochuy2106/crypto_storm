# Crypto Storm Demo (Apache Storm + WebSocket + Python)

## Setup
```bash
sudo apt update
sudo apt install -y openjdk-17-jdk python3-venv python3-pip curl
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
sudo curl -sL https://raw.githubusercontent.com/technomancy/leiningen/stable/bin/lein -o /usr/local/bin/lein
sudo chmod +x /usr/local/bin/lein
lein
