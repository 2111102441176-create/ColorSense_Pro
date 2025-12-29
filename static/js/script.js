const form = document.getElementById('uploadForm');
const fileInput = document.getElementById('fileInput');
const msg = document.getElementById('msg');
const resultArea = document.getElementById('resultArea');
const preview = document.getElementById('preview');
const paletteDiv = document.getElementById('palette');
const dominantName = document.getElementById('dominantName');

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const file = fileInput.files[0];
  if(!file) return;
  msg.innerHTML = '<div class="spinner-border text-primary" role="status"><span class="visually-hidden">Loading...</span></div> Analisis...';
  const formData = new FormData();
  formData.append('file', file);

  try {
    const res = await fetch('/analyze', { method: 'POST', body: formData });
    const data = await res.json();
    if(data.error){
      msg.innerHTML = `<div class="alert alert-danger">${data.error}</div>`;
      return;
    }
    msg.innerHTML = '<div class="alert alert-success">Analisis selesai</div>';
    resultArea.style.display = 'block';
    preview.src = 'data:image/jpeg;base64,' + data.image_b64;
    dominantName.textContent = data.dominant_name;

    // build palette
    paletteDiv.innerHTML = '';
    data.palette.forEach(p => {
      const color = p.color;
      const percent = p.percent;
      const hex = rgbToHex(color[0], color[1], color[2]);
      const card = document.createElement('div');
      card.className = 'p-2 text-center rounded';
      card.style.width = '110px';
      card.innerHTML = `
        <div style="height:60px; background:${hex}; border-radius:6px; border:1px solid #ddd"></div>
        <small class="d-block mt-2">${hex}</small>
        <small class="d-block text-muted">${percent}%</small>
      `;
      paletteDiv.appendChild(card);
    });

  } catch (err) {
    console.error(err);
    msg.innerHTML = `<div class="alert alert-danger">Terjadi kesalahan saat memproses gambar.</div>`;
  }
});

function componentToHex(c) {
  var hex = c.toString(16);
  return hex.length == 1 ? "0" + hex : hex;
}

function rgbToHex(r, g, b) {
  return "#" + componentToHex(r) + componentToHex(g) + componentToHex(b);
}
