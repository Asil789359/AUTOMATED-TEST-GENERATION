def generate_database(database, endpoints):
    if database == "MongoDB":
        schema = "// MongoDB schema\n"
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            resource = path.split('/')[-1]
            schema += f"const {resource}Schema = new mongoose.Schema({{ name: String }});\n"
    elif database == "PostgreSQL":
        schema = "-- PostgreSQL schema\n"
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            resource = path.split('/')[-1]
            schema += f"CREATE TABLE {resource} (id SERIAL PRIMARY KEY, name VARCHAR(255));\n"
    elif database == "MySQL":
        schema = "-- MySQL schema\n"
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            resource = path.split('/')[-1]
            schema += f"CREATE TABLE {resource} (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255));\n"
    else:
        schema = "# Database schema not implemented"

    return schema
