*** Settings ***
Documentation    Central test configuration and global test variables.
...              Client-specific values (host, login, page URLs) come from clients.py for the
...              client in ${CLIENT}. Pick one with:  robot --variable CLIENT:chargein tests/chargein
Variables        clients.py    ${CLIENT}

*** Variables ***
${CLIENT}                       electreefi
${BROWSER}                      chrome
${HEADLESS}                     false
${DEFAULT_TIMEOUT}              30s
${IMPLICIT_WAIT}                5s
