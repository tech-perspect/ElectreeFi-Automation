#!/bin/bash
cd /home/amit/automation-framework
source venv/bin/activate
echo 'Running ChargeIN Web CMS Smoke Tests in Headless Chrome...'
robot -v CLIENT:chargein -v BROWSER:chrome -v HEADLESS:true -d results/chargein tests/chargein/smoke_tests.robot
