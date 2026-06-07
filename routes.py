from flask import request, jsonify
from datetime import datetime
import numpy as np
from models import evaluate_all, find_best_model

# Storage for datasets (in-memory for simplicity)
datasets = {}
dataset_counter = 0

def register_routes(app):
    """Register all API routes with the Flask app"""
    
    @app.route('/api/health', methods=['GET'])
    def health():
        return jsonify({"status": "healthy", "service": "Big-O Detective Backend"})
    
    @app.route('/api/dataset', methods=['POST'])
    def create_dataset():
        """Create a new dataset from provided data"""
        global dataset_counter
        
        data = request.get_json()
        
        if not data or 'points' not in data:
            return jsonify({"error": "No data points provided"}), 400
        
        points = data['points']
        if not isinstance(points, list):
            return jsonify({"error": "Points must be a list"}), 400
        
        # Validate points
        for point in points:
            if not isinstance(point, dict) or 'inputSize' not in point or 'runtime' not in point:
                return jsonify({"error": "Each point must have inputSize and runtime"}), 400
            if point['inputSize'] <= 0:
                return jsonify({"error": "Input size must be positive"}), 400
            if point['runtime'] < 0:
                return jsonify({"error": "Runtime cannot be negative"}), 400
        
        dataset_counter += 1
        dataset_id = str(dataset_counter)
        
        datasets[dataset_id] = {
            "id": dataset_id,
            "points": points,
            "created_at": datetime.now().isoformat()
        }
        
        return jsonify({"id": dataset_id, "message": "Dataset created successfully"}), 201
    
    @app.route('/api/dataset/<dataset_id>', methods=['GET'])
    def get_dataset(dataset_id):
        """Get a dataset by ID"""
        if dataset_id not in datasets:
            return jsonify({"error": "Dataset not found"}), 404
        
        return jsonify(datasets[dataset_id])
    
    @app.route('/api/dataset/<dataset_id>', methods=['DELETE'])
    def delete_dataset(dataset_id):
        """Delete a dataset by ID"""
        if dataset_id not in datasets:
            return jsonify({"error": "Dataset not found"}), 404
        
        del datasets[dataset_id]
        return jsonify({"message": "Dataset deleted successfully"}), 200
    
    @app.route('/api/analyze', methods=['POST'])
    def analyze():
        """Run complexity analysis on a dataset"""
        data = request.get_json()
        
        if not data or 'datasetId' not in data:
            return jsonify({"error": "Dataset ID required"}), 400
        
        dataset_id = data['datasetId']
        if dataset_id not in datasets:
            return jsonify({"error": "Dataset not found"}), 404
        
        dataset = datasets[dataset_id]
        points = dataset['points']
        
        if len(points) < 2:
            return jsonify({"error": "At least 2 data points required for analysis"}), 400
        
        sizes = np.array([p['inputSize'] for p in points])
        times = np.array([p['runtime'] for p in points])
        
        results = evaluate_all(sizes, times)
        best = find_best_model(results)
        
        return jsonify({
            "datasetId": dataset_id,
            "results": results,
            "bestModel": best
        })
    
    @app.route('/api/report', methods=['POST'])
    def generate_report():
        """Generate a text report for analysis results"""
        data = request.get_json()
        
        if not data or 'results' not in data or 'bestModel' not in data:
            return jsonify({"error": "Results and bestModel required"}), 400
        
        results = data['results']
        best = data['bestModel']
        
        report_lines = [
            "BIG-O DETECTIVE REPORT",
            "======================",
            ""
        ]
        
        for r in results:
            report_lines.append(f"{r['modelName']} : {r['score']:.6f}")
        
        report_lines.append("")
        report_lines.append(f"BEST MODEL : {best['modelName']}")
        report_lines.append(f"CONFIDENCE : {best['score'] * 100:.2f}%")
        
        report = "\n".join(report_lines)
        
        # Save to file
        import os
        os.makedirs('reports', exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'reports/report_{timestamp}.txt'
        
        with open(filename, 'w') as f:
            f.write(report)
        
        return jsonify({
            "report": report,
            "filename": filename
        })
