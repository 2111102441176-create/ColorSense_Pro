from flask import Flask, render_template, request, jsonify, send_from_directory, url_for
from PIL import Image
import numpy as np
import os
from sklearn.cluster import KMeans
from collections import Counter
import io
import base64
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
ALLOWED_EXT = {'png','jpg','jpeg','gif'}

# Basic color map for naming
BASIC_COLORS = {
    'Merah': (255,0,0),
    'Hijau': (0,128,0),
    'Biru': (0,0,255),
    'Kuning': (255,255,0),
    'Cyan': (0,255,255),
    'Magenta': (255,0,255),
    'Hitam': (0,0,0),
    'Putih': (255,255,255),
    'Abu-abu': (128,128,128),
    'Orange': (255,165,0),
    'Coklat': (150,75,0),
    'Ungu': (128,0,128)
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.',1)[1].lower() in ALLOWED_EXT

def resize_for_processing(img, max_size=250):
    # keep aspect ratio
    img.thumbnail((max_size, max_size))
    return img

def extract_palette(img, n_colors=3):
    img = resize_for_processing(img)
    arr = np.array(img)
    if arr.ndim == 2:  # grayscale
        arr = np.stack([arr]*3, axis=-1)
    arr = arr.reshape(-1,3)
    # Remove transparent or near-white/near-black? keep all for simplicity
    kmeans = KMeans(n_clusters=n_colors, random_state=42).fit(arr)
    counts = Counter(kmeans.labels_)
    center_colors = kmeans.cluster_centers_.astype(int)
    total = sum(counts.values())
    # Sort by count desc
    ordered = sorted([(center_colors[i], counts[i]) for i in counts], key=lambda x: -x[1])
    palette = []
    for color, cnt in ordered:
        percent = round(cnt/total*100,2)
        palette.append({'color': color.tolist(), 'percent': percent})
    return palette

def rgb_to_name(rgb):
    # Find nearest BASIC_COLORS by Euclidean distance
    r,g,b = rgb
    best = None
    best_dist = None
    for name, (rr,gg,bb) in BASIC_COLORS.items():
        dist = (r-rr)**2 + (g-gg)**2 + (b-bb)**2
        if best is None or dist < best_dist:
            best = name
            best_dist = dist
    return best

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return jsonify({'error':'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error':'No selected file'}), 400
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)
        img = Image.open(save_path).convert('RGB')
        palette = extract_palette(img, n_colors=4)
        # Determine dominant color name from top palette
        dominant = palette[0]['color']
        name = rgb_to_name(dominant)
        # Encode image for immediate preview return
        buffered = io.BytesIO()
        img.thumbnail((600,600))
        img.save(buffered, format="JPEG")
        img_b64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
        return jsonify({
            'palette': palette,
            'dominant_name': name,
            'image_b64': img_b64,
            'filename': filename
        })
    else:
        return jsonify({'error':'File type not allowed'}), 400

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)
