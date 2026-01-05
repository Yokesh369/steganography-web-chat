from flask import Flask, render_template, request, send_from_directory, redirect, url_for,flash 
 
import os 
from stego_eol import ( 
    generate_rsa_keypair, 
    hide_message_in_css, 
    extract_message_from_css, 
) 
 
app = Flask(__name__) 
app.secret_key = "dev-secret"  # for flash messages only
# In-memory keypair for demo; in a real app, store per user 
PRIVATE_KEY, PUBLIC_KEY = generate_rsa_keypair() 
 
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
STATIC_DIR = os.path.join(BASE_DIR, "static") 
 
 
@app.route("/", methods=["GET"]) 
def index(): 
    return render_template("index.html") 
 
 
@app.route("/encode", methods=["POST"]) 
def encode(): 
    """ 
    Take plaintext from form, hide it in base.css, 
    produce encoded.css, and show a link to it. 
    """ 
    message = request.form.get("message", "").strip() 
    if not message: 
        flash("Message cannot be empty.") 
        return redirect(url_for("index")) 
 
    cover_path = os.path.join(STATIC_DIR, "base.css") 
    with open(cover_path, "r", encoding="utf-8") as f: 
        cover_css = f.read() 
 
    stego_css = hide_message_in_css(message, cover_css, PUBLIC_KEY) 
    encoded_path = os.path.join(STATIC_DIR, "encoded.css") 
    with open(encoded_path, "w", encoding="utf-8") as f: 
        f.write(stego_css) 

    flash("Message hidden in encoded.css. You can download it now.") 
    return redirect(url_for("index"))
 
@app.route("/decode", methods=["POST"]) 
def decode(): 
    """ 
    Read encoded.css from static, extract and decrypt message. 
    """ 
    encoded_path = os.path.join(STATIC_DIR, "encoded.css") 
    if not os.path.exists(encoded_path): 
        flash("encoded.css not found. Encode a message first.") 
        return redirect(url_for("index")) 
 
    with open(encoded_path, "r", encoding="utf-8") as f: 
        stego_css = f.read() 
 
    try: 
        message = extract_message_from_css(stego_css, PRIVATE_KEY) 
        flash(f"Decoded message: {message}") 
    except Exception as e: 
        flash(f"Decoding failed: {e}") 
 
    return redirect(url_for("index"))


@app.route("/static/<path:filename>") 
def static_files(filename): 
    # allow downloading encoded.css 
    return send_from_directory(STATIC_DIR, filename) 
 
if __name__ == "__main__": 
    # Run the dev server 
    app.run(debug=True) 