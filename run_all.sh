#!/bin/bash

while true
do
  echo "🚀 Starting Bots..."

  python bot.py &
  python bot1.py &
  python bot2.py &

  wait

  echo "⚠️ Bots crashed, restarting in 3 sec..."
  sleep 3
done
