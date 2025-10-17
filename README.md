# Profile API with Cat Facts

A simple RESTful API built with Flask that returns profile information along with random cat facts from an external API.

## Features

- RESTful `/me` endpoint returning JSON profile data
- Integration with Cat Facts API for dynamic content
- ISO 8601 formatted timestamps
- Graceful error handling with fallback messages
- Environment variable configuration

## API Response Format

```json
{
  "status": "success",
  "user": {
    "email": "your.email@example.com",
    "name": "Your Full Name",
    "stack": "Python/Flask"
  },
  "timestamp": "2025-10-18T14:30:45.123456+00:00",
  "fact": "A cat's purr vibrates at a frequency of 25 to 150 hertz."
}
```

## Prerequisites

- Python 3.8 or higher
- [uv](https://github.com/astral-sh/uv) (recommended) or pip

## Installation

### Option 1: Using uv (Recommended)

1. **Clone the repository:**

   ```bash
   git clone <your-repo-url>
   cd <your-repo-name>
   ```

2. **Install dependencies:**

   ```bash
   uv sync
   ```

3. **Create a `.env` file:**

   ```bash
   cp .env.example .env
   ```

4. **Edit `.env` with your information:**

   ```env
   EMAIL=your.email@example.com
   NAME=Your Full Name
   STACK=Python/Flask
   ```

5. **Run the application:**

   ```bash
   uv run python app.py
   ```

### Option 2: Using pip and venv

1. **Clone the repository:**

   ```bash
   git clone <your-repo-url>
   cd <your-repo-name>
   ```

2. **Create a virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Create a `.env` file:**

   ```bash
   cp .env.example .env
   ```

5. **Edit `.env` with your information:**

   ```env
   EMAIL=your.email@example.com
   NAME=Your Full Name
   STACK=Python/Flask
   ```

6. **Run the application:**

   ```bash
   python app.py
   ```

## Usage

Once the server is running, you can access the API at:

```
http://localhost:5000/me
```

### Using curl

```bash
curl http://localhost:5000/me
```

### Using a browser

Simply navigate to `http://localhost:5000/me`

## Project Structure

```
.
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .env                  # Your environment variables (not committed)
├── .gitignore           # Git ignore file
└── README.md            # This file
```

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `EMAIL` | Your email address | `john.doe@example.com` |
| `NAME` | Your full name | `John Doe` |
| `STACK` | Your backend stack | `Python/Flask` |

## API Endpoints

### GET `/`

Health check endpoint

**Response:**

```
Hello world
```

### GET `/me`

Returns profile information with a random cat fact

**Response:** 200 OK

```json
{
  "status": "success",
  "user": {
    "email": "your.email@example.com",
    "name": "Your Full Name",
    "stack": "Python/Flask"
  },
  "timestamp": "2025-10-18T14:30:45.123456+00:00",
  "fact": "Cats sleep 70% of their lives."
}
```

## Error Handling

- If the Cat Facts API is unavailable, the endpoint will return: `"fact": "Unable to fetch cat fact at this time."`
- The API will still return a 200 status code with all other information intact
- Internal errors return appropriate error messages with 500 status codes

## Dependencies

- **Flask** - Web framework
- **requests** - HTTP library for external API calls
- **python-decouple** - Environment variable management
