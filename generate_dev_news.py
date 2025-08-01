import os

# Define base project name and folder structure
project_name = "dev-news-k8s"
folders = [
    f"{project_name}",
    f"{project_name}/src",
    f"{project_name}/src/articles",
]

# Create directories
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create index.html
index_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Dev News</title>
</head>
<body>
  <h1>Welcome to My Dev News Site</h1>
  <p><a href="articles/article1.html">Read the first article</a></p>
</body>
</html>
"""

with open(f"{project_name}/src/index.html", "w") as f:
    f.write(index_html)

# Create article1.html
article_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Article 1</title>
</head>
<body>
  <h2>Intro to DevOps</h2>
  <p>This is a simple article about DevOps for beginners.</p>
</body>
</html>
"""

with open(f"{project_name}/src/articles/article1.html", "w") as f:
    f.write(article_html)

print(f"✅ Project '{project_name}' created successfully with basic HTML pages.")
