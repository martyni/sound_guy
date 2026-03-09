#!/bin/bash -x
source ~/.credentials
export NAME=aster
export PORT=4343
export PYTHON=$(which python)
local_build () {
/bin/cat <<EOM > ${NAME}.service
[Unit]
Description=${NAME} is the Soundbot for the askMartyn Stream
After=network.target
StartLimitIntervalSec=0
[Service]
Environment="TO_READ=${TO_READ}"
Environment="READ=${READ}"
Environment="WAIT=${WAIT}"
Environment="PING=${PING}"
Type=simple
Restart=always
WorkingDirectory=$(pwd)
RestartSec=1
User=${USER}
ExecStart=${PYTHON} app.py
[Install]
WantedBy=multi-user.target
EOM

sudo mv ${NAME}.service /etc/systemd/system/
pip install -r requirements.txt
sudo systemctl disable ${NAME}
sudo systemctl stop ${NAME}
#netstat -ntlp | awk /${PORT}/'{print $7}' | awk -F '/' '{print $1}' | sudo xargs kill 
sudo systemctl daemon-reload
sudo systemctl enable ${NAME}
sudo systemctl start ${NAME}
for i in {1..15}; do 
    export rand=$(base64 -w 5 /dev/urandom | head -n 1)
    echo ${rand} > ${TO_READ}
    echo "Sleeping ${i}"
    sleep ${i}
    #grep ${rand} ${READ} && grep -q ${rand} ${TO_READ} && break
    if [ "$(grep -c "${rand}" ${TO_READ})" -lt 1 ]; then
       if [ "$(grep -c "${rand}" ${READ})" -ge 1 ]; then
	       break 
       fi
    fi
    echo -en "${TO_REA} found ${RAND} : "
    grep -c "${rand}" ${TO_READ} 
    echo -en "${READ_FILE} found ${RAND} : "
    grep -c "${rand}" ${READ} 
    echo 
    sudo systemctl stop ${NAME}
    sudo systemctl start ${NAME}
done
}

local_build && echo success || echo fail
