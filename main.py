from flask import Flask, Response, redirect, render_template, request, url_for

app = Flask(__name__)


def public_url(endpoint):
    # PythonAnywhere terminates HTTPS before forwarding requests to Flask.
    scheme = 'https' if request.host.endswith('.pythonanywhere.com') else request.scheme
    return url_for(endpoint, _external=True, _scheme=scheme)


@app.context_processor
def page_metadata():
    return {'canonical_url': public_url(request.endpoint)}


@app.route('/robots.txt')
def robots():
    return Response(
        f"User-agent: *\nAllow: /\nSitemap: {public_url('sitemap')}\n",
        mimetype='text/plain',
    )


@app.route('/sitemap.xml')
def sitemap():
    urls = [public_url(page) for page in ('index', 'about', 'projects', 'contact')]
    return Response(render_template('sitemap.xml', urls=urls), mimetype='application/xml')


@app.route('/')
def index():
    return render_template('home.html')

@app.route('/home')
def home():
    return redirect(url_for('index'), code=301)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
