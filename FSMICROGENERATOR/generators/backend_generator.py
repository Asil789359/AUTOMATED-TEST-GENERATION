def generate_backend(service_name, backend_lang, endpoints, database):
    if backend_lang == "Node.js":
        code = f"""
const express = require('express');
const mongoose = require('mongoose');
const app = express();

app.use(express.json());

// Connect to {database}
mongoose.connect('mongodb://localhost:27017/{service_name}', {{ useNewUrlParser: true }});

"""
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            code += f"app.{method.lower()}('{path}', (req, res) => {{ res.send('{service_name} {method} {path}'); }});\n"

        code += f"""
app.listen(3000, () => console.log('{service_name} running on port 3000'));
"""
    elif backend_lang == "Python":
        code = f"""
from flask import Flask
app = Flask(__name__)

"""
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            code += f"@app.route('{path}', methods=['{method}'])\ndef {path.replace('/', '_').strip('_')}():\n    return '{service_name} {method} {path}'\n\n"

        code += "if __name__ == '__main__':\n    app.run()\n"
    else:
        code = "# Java backend not implemented yet"

    return code
