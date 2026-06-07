# Big-O Detective Backend

A Python Flask REST API backend for analyzing algorithm time complexity by fitting runtime data to various Big-O complexity models.

## Features

- **REST API Endpoints** for all complexity analysis operations
- **Dataset Management**: Create, retrieve, and delete datasets
- **Complexity Analysis**: Evaluate data against multiple complexity models using R² scoring
- **Report Generation**: Generate detailed text reports with analysis results
- **CORS Support**: Enabled for cross-origin requests from frontend

## API Endpoints

### Health Check
```
GET /api/health
```
Returns the health status of the backend service.

### Create Dataset
```
POST /api/dataset
Content-Type: application/json

{
  "points": [
    {"inputSize": 100, "runtime": 0.5},
    {"inputSize": 200, "runtime": 1.2},
    {"inputSize": 400, "runtime": 2.8}
  ]
}
```
Creates a new dataset and returns its ID.

### Get Dataset
```
GET /api/dataset/{id}
```
Retrieves a dataset by its ID.

### Delete Dataset
```
DELETE /api/dataset/{id}
```
Deletes a dataset by its ID.

### Run Analysis
```
POST /api/analyze
Content-Type: application/json

{
  "datasetId": "1"
}
```
Runs complexity analysis on the specified dataset and returns results for all models.

### Generate Report
```
POST /api/report
Content-Type: application/json

{
  "results": [
    {"modelName": "O(1)", "score": 0.85},
    {"modelName": "O(n)", "score": 0.98}
  ],
  "bestModel": {"modelName": "O(n)", "score": 0.98}
}
```
Generates a text report and saves it to the reports directory.

## Installation

### Requirements
- Python 3.8 or later
- pip

### Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the backend server:
```bash
python app.py
```

The server will start on `http://localhost:5000`

## Complexity Models Supported

- O(1) - Constant
- O(log n) - Logarithmic
- O(n) - Linear
- O(n log n) - Linearithmic
- O(n²) - Quadratic
- O(n³) - Cubic

## Project Structure

```
Big-O_Detective_Backend/
├── app.py              # Flask application setup and configuration
├── models.py           # Business logic (ComplexityModel, R² calculation)
├── routes.py           # API endpoint handlers
├── requirements.txt    # Python dependencies
├── reports/           # Generated reports (auto-created)
└── README.md          # This file
```

## Architecture

The backend follows a modular architecture:

- **app.py**: Flask application initialization, CORS setup, and route registration
- **models.py**: Core business logic including:
  - ComplexityModel class with static methods for each complexity function
  - compute_r2() function for R² score calculation
  - evaluate_all() function to test all models against data
  - find_best_model() function to identify the best fitting model
- **routes.py**: API endpoint handlers that use the models and manage dataset storage

This separation makes the code:
- **More maintainable**: Each file has a single responsibility
- **More testable**: Business logic can be tested independently of Flask
- **More scalable**: Easy to add new models or endpoints without modifying existing code

## How It Works

The backend uses the same R² (coefficient of determination) algorithm as the frontend:
1. Transforms input sizes according to each complexity model
2. Performs linear regression to compute R² score
3. Returns scores for all models and identifies the best fit
4. Generates reports with detailed analysis

## Integration with Frontend

The frontend can communicate with this backend via HTTP requests:
- The C++ frontend can use libcurl or similar HTTP library
- Alternatively, a web-based frontend can use fetch/axios
- All endpoints return JSON responses

## Data Storage

Currently uses in-memory storage for datasets. For production use, consider:
- SQLite for persistent storage
- PostgreSQL for multi-user scenarios
- Redis for caching

## Error Handling

The API returns appropriate HTTP status codes:
- 200: Success
- 201: Created
- 400: Bad Request (invalid input)
- 404: Not Found (dataset doesn't exist)
- 500: Server Error
