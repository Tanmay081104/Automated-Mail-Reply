# Automated Mail Reply

An automated email processing system that fetches, classifies, and manages emails with PostgreSQL integration.

## Features

- Email fetching and processing
- Email classification using machine learning
- PostgreSQL database integration
- Email forwarding capabilities
- REST API interface

## Project Structure

- `main.py` - Main application entry point
- `email_fetcher.py` - Email fetching functionality
- `email_classifier.py` - Email classification logic
- `email_forwarder.py` - Email forwarding utilities
- `db.py` - Database operations and connection
- `api.py` - REST API endpoints
- `requirements.txt` - Python dependencies

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure environment variables in `.env` file:
   - Database connection details
   - Email credentials
   - API configurations

3. Run the application:
   ```bash
   python main.py
   ```

## Requirements

See `requirements.txt` for Python package dependencies.

## Configuration

Create a `.env` file with your configuration settings (refer to `.env.example` if available).

## Usage

The system automatically processes emails and provides API endpoints for interaction.
