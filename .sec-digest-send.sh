#!/usr/bin/env bash
MSG=$(cat .pending-notify/security-digest-2026-12-17.md)
./notify "$MSG"
