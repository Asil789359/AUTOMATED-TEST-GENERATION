#!/usr/bin/env python3
"""
Generator module for the Autonomous Test Generation Platform.

Generates Playwright test scripts based on analyzed user flows.
"""

import os

def generate_tests(flows, output_dir="tests"):
    """
    Generate Playwright test files for each user flow.

    flows: List of flows, each flow is a list of (url, action) tuples.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for i, flow in enumerate(flows):
        test_code = generate_test_code(flow, i)
        filename = f"test_flow_{i+1}.py"
        filepath = os.path.join(output_dir, filename)

        with open(filepath, 'w') as f:
            f.write(test_code)

def generate_test_code(flow, flow_id):
    """
    Generate Python code for a single test flow using Playwright.
    """
    code_lines = [
        "from playwright.sync_api import sync_playwright",
        "",
        "def test_flow_{}():".format(flow_id + 1),
        "    with sync_playwright() as p:",
        "        browser = p.chromium.launch(headless=True)",
        "        page = browser.new_page()",
        ""
    ]

    for step in flow:
        url, action = step[0], step[1]

        if action == 'navigate':
            code_lines.append(f"        page.goto('{url}')")
        elif action == 'end':
            # End of flow, perhaps assert something
            code_lines.append("        # End of flow")
        elif action == 'submit_form':
            # For simplicity, assume form submission
            code_lines.append(f"        page.goto('{url}')  # Assuming form action")
        elif action == 'fill_form':
            # This is more complex; for now, just navigate
            form_data = step[2] if len(step) > 2 else {}
            code_lines.append(f"        # Fill form at {url}")
            # Add code to fill inputs, but simplified
            for inp in form_data.get('inputs', []):
                if inp['name']:
                    code_lines.append(f"        page.fill('input[name=\"{inp['name']}\"]', 'test_value')")
            code_lines.append(f"        page.click('input[type=\"submit\"]')")

    code_lines.extend([
        "",
        "        browser.close()",
        "",
        "if __name__ == '__main__':",
        "    test_flow_{}()".format(flow_id + 1)
    ])

    return "\n".join(code_lines)
