#!/usr/bin/env python3
"""
Script para inicializar la base de datos del bot de trading.
Ejecutar una sola vez para crear las tablas.
"""

from models.database import init_database

if __name__ == "__main__":
    print("Initializing trading bot database...")
    init_database()
    print("Database initialized successfully!")
    print("You can now run the bot with: python main.py")