# Bakery Management System

A Django web application for managing cake information and baker profiles.

## Features

- Display a list of available cakes with their details
- Add new cakes with name, price, weight, description and image
- Edit existing cake information
- User authentication system with baker profiles
- Each baker can manage their own cakes

## About

This project was developed as a laboratory exercise for the subject **Design of Human Computer Interaction** at FCSE(FINKI).

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run migrations:
   ```bash
   python manage.py migrate
   ```

3. Start the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

- Visit the homepage to see all available cakes
- Register an account and create a baker profile
- Add and edit your own cakes
- Access the admin panel at `/admin/` for full management