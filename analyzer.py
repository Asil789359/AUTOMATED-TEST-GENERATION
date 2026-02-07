#!/usr/bin/env python3
"""
Analyzer module for the Autonomous Test Generation Platform.

Analyzes crawled data to identify user flows and build a graph of interactions.
"""

import networkx as nx
from urllib.parse import urlparse

def analyze_flows(crawled_data):
    """
    Analyze the crawled data to identify user flows.

    Returns a list of flows, where each flow is a list of (url, action) tuples.
    """
    # Build a graph of pages and links
    G = nx.DiGraph()

    for url, data in crawled_data.items():
        G.add_node(url, **data)

        for link in data['links']:
            if link in crawled_data:
                G.add_edge(url, link, action='navigate')

        # Add edges for forms (potential submissions)
        for form in data['forms']:
            if form['action'] and form['action'] in crawled_data:
                G.add_edge(url, form['action'], action='submit_form', form_data=form)

    # Identify potential user flows (simple paths from root to leaves)
    flows = []
    base_url = list(crawled_data.keys())[0] if crawled_data else None

    if base_url:
        # Find all simple paths from base_url to other pages (up to certain length)
        for target in crawled_data:
            if target != base_url:
                try:
                    paths = list(nx.all_simple_paths(G, base_url, target, cutoff=5))
                    for path in paths:
                        flow = []
                        for i in range(len(path) - 1):
                            edge_data = G.get_edge_data(path[i], path[i+1])
                            flow.append((path[i], edge_data.get('action', 'navigate')))
                        flow.append((path[-1], 'end'))
                        flows.append(flow)
                except nx.NetworkXNoPath:
                    continue

    # Also identify flows involving forms
    form_flows = []
    for url, data in crawled_data.items():
        for form in data['forms']:
            if form['action']:
                form_flows.append([
                    (url, 'navigate'),
                    (url, 'fill_form', form),
                    (form['action'], 'submit_form')
                ])

    flows.extend(form_flows)

    return flows
