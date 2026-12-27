#!/bin/sh
# Kirim source dari Mac ke PinguTerm lalu pasang.  Pakai: ./deploy.sh [root@ip]
set -e
HOST=${1:-root@192.168.100.240}
cd "$(dirname "$0")"
ssh "$HOST" 'rm -rf /tmp/pinguterm-src && mkdir -p /tmp/pinguterm-src'
COPYFILE_DISABLE=1 tar --no-xattrs --exclude __pycache__ --exclude .DS_Store -cf - pinguterm box | ssh "$HOST" 'tar -xf - -C /tmp/pinguterm-src'
ssh "$HOST" 'sh /tmp/pinguterm-src/box/install.sh && rm -rf /tmp/pinguterm-src'
