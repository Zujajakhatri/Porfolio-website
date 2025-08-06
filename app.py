from flask import Flask, render_template, request, redirect, flash, send_from_directory

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Flash messages ke liye zaroori hai

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # For now, just print the message
        print(f"New message from {name} ({email}): {message}")
        
        flash("Your message has been sent successfully!")
        return redirect('/contact')

    return render_template('contact.html')

@app.route('/project')
def projects():
    # Aapne project.html likha hai, lekin aapki file projects.html hai.
    # Agar filename projects.html hai, to yahan change karein.
    return render_template('project.html')

@app.route('/download/<filename>')
def download_file(filename):
    # 'data' folder se files send karein
    return send_from_directory('data', filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)