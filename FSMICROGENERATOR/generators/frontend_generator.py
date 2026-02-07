def generate_frontend(service_name, frontend_framework, endpoints):
    if frontend_framework == "React":
        code = f"""
import React from 'react';

function App() {{
  return (
    <div>
      <h1>{service_name}</h1>
"""
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            code += f"      <button onClick={{() => fetch('{path}')}}>{method} {path}</button><br/>\n"

        code += """
    </div>
  );
}

export default App;
"""
    elif frontend_framework == "Vue":
        code = f"""
<template>
  <div>
    <h1>{service_name}</h1>
"""
        for endpoint in endpoints.split('\n'):
            method, path = endpoint.split()
            code += f"    <button @click=\"callApi('{path}')\">{method} {path}</button><br>\n"

        code += """
  </div>
</template>

<script>
export default {
  methods: {
    callApi(path) {
      fetch(path);
    }
  }
}
</script>
"""
    else:
        code = "# Angular frontend not implemented yet"

    return code
