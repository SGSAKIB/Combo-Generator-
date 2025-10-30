# Combolist Generator

A full-stack web application that generates keyword combinations for SEO, marketing, and research purposes. This is a recreation of the popular Streamlit-based Combolist Generator, now available as a standalone application suitable for self-hosting.

## Features

- **Keyword Combination Generation**: Enter a keyword and generate a list of relevant long-tail keyword combinations.
- **Customizable Output**: Specify the number of entries you want to generate (1-10,000).
- **Copy to Clipboard**: Easily copy the generated list to your clipboard with a single click.
- **Download as TXT**: Export the generated combolist as a text file for further use.
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices.
- **Fast and Lightweight**: Built with Flask for quick response times and minimal resource usage.

## Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python 3.11+ with Flask
- **Containerization**: Docker (optional)
- **Hosting**: Compatible with Render, Heroku, DigitalOcean, AWS, and other platforms supporting Python applications

## Project Structure

```
combolist-generator/
├── app.py                 # Flask backend application
├── index.html             # Frontend HTML/CSS/JS
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── .gitignore             # Git ignore rules
├── README.md              # This file
└── SPECIFICATION.md       # Technical specification
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (for version control)

### Local Setup

1. **Clone the repository** (or download the source files):
   ```bash
   git clone https://github.com/yourusername/combolist-generator.git
   cd combolist-generator
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Access the application**:
   Open your web browser and navigate to `http://localhost:5000`

## Usage

1. **Enter a Keyword**: Type a keyword in the input field (e.g., "amazon", "python", "web development").
2. **Set Number of Entries**: Use the input field or +/- buttons to specify how many combinations you want (1-10,000).
3. **Optional - Show in Portal**: Check the checkbox if you want to display the results in the portal (feature for future enhancement).
4. **Generate**: Click the "Generate Combolist" button.
5. **View Results**: The generated list will appear below the form.
6. **Copy or Download**: Use the "Copy to Clipboard" or "Download as TXT" buttons to save the results.

## API Specification

### Endpoint: `/api/generate`

**Method**: `POST`

**Request Body**:
```json
{
  "keyword": "string",
  "num_entries": integer
}
```

**Response (Success - 200)**:
```json
{
  "status": "success",
  "combolist": [
    "keyword combination 1",
    "keyword combination 2",
    "..."
  ]
}
```

**Response (Error - 400/500)**:
```json
{
  "status": "error",
  "message": "Error description"
}
```

**Example Request**:
```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"keyword": "python", "num_entries": 10}'
```

## Deployment

### Option 1: Deploy to Render

1. **Create a Render account** at https://render.com
2. **Connect your GitHub repository** to Render
3. **Create a new Web Service**:
   - Select your repository
   - Set the build command: `pip install -r requirements.txt`
   - Set the start command: `python app.py`
   - Set environment variable `PORT` to `5000`
4. **Deploy** by clicking "Create Web Service"

### Option 2: Deploy to Heroku

1. **Create a Heroku account** at https://www.heroku.com
2. **Install the Heroku CLI** from https://devcenter.heroku.com/articles/heroku-cli
3. **Login to Heroku**:
   ```bash
   heroku login
   ```
4. **Create a Heroku app**:
   ```bash
   heroku create your-app-name
   ```
5. **Deploy**:
   ```bash
   git push heroku main
   ```

### Option 3: Deploy with Docker

1. **Build the Docker image**:
   ```bash
   docker build -t combolist-generator .
   ```

2. **Run the container**:
   ```bash
   docker run -p 5000:5000 combolist-generator
   ```

3. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

### Option 4: Deploy to DigitalOcean App Platform

1. **Create a DigitalOcean account** at https://www.digitalocean.com
2. **Connect your GitHub repository** to DigitalOcean
3. **Create a new App**:
   - Select your repository
   - Choose Python as the runtime
   - Set the build command: `pip install -r requirements.txt`
   - Set the run command: `python app.py`
4. **Deploy** by clicking "Create App"

## Configuration

### Environment Variables

- `PORT`: The port on which the application runs (default: 5000)
- `FLASK_ENV`: Set to `production` for production deployments
- `FLASK_DEBUG`: Set to `False` for production deployments

### Example `.env` file (for local development):
```
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
```

## Customization

### Modifying the Suffix List

To customize the keywords used for combination generation, edit the `SUFFIXES` list in `app.py`:

```python
SUFFIXES = [
    "your custom suffix 1",
    "your custom suffix 2",
    # ... add more suffixes
]
```

### Styling

To customize the appearance, modify the CSS in the `<style>` section of `index.html`.

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution**: Ensure you've activated the virtual environment and installed dependencies:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Issue: "Address already in use"
**Solution**: The port 5000 is already in use. Either:
- Stop the process using port 5000
- Change the port by setting the `PORT` environment variable:
  ```bash
  PORT=8000 python app.py
  ```

### Issue: CORS errors in the browser console
**Solution**: Ensure Flask-CORS is installed:
```bash
pip install Flask-CORS
```

## Performance Considerations

- **Maximum Entries**: The application can generate up to 10,000 entries. Requesting more may take longer.
- **Keyword Length**: Shorter keywords perform better than longer ones.
- **Server Resources**: For production deployments, ensure your hosting platform has adequate CPU and memory.

## Security

- **Input Validation**: All user inputs are validated on both frontend and backend.
- **CORS Protection**: CORS is configured to allow requests from the same origin.
- **No Data Storage**: The application does not store any user data or generated lists.
- **No External API Calls**: All processing is done locally without calling external APIs.

## License

This project is open-source and available under the MIT License. See the LICENSE file for details.

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

## Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

## Credits

- Original Streamlit version: Inspired by the popular Streamlit Combolist Generator
- Recreated and enhanced as a standalone full-stack application

## Changelog

### Version 1.0.0 (Initial Release)
- Full-stack implementation with Flask backend
- HTML/CSS/JavaScript frontend
- Copy to clipboard functionality
- Download as TXT functionality
- Responsive design
- Docker support
- Comprehensive documentation

---

**Last Updated**: October 31, 2025

**Status**: Active and maintained
