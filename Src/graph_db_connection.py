from SPARQLWrapper import SPARQLWrapper, JSON

def query_graphdb(question_keywords, endpoint_url="http://localhost:7200/repositories/graph_project"):
    sparql = SPARQLWrapper(endpoint_url)

    keyword_filter = " || ".join([
        f'CONTAINS(LCASE(STR(?o)), "{kw.lower()}") || CONTAINS(LCASE(STR(?s)), "{kw.lower()}")'
        for kw in question_keywords
    ])
    
    detect_query = f"""
    SELECT DISTINCT ?s WHERE {{
        ?s ?p ?o .
        FILTER (
            (isLiteral(?o) || isIRI(?o)) &&
            ({keyword_filter})
        )
    }} 
    """
    sparql.setQuery(detect_query)
    sparql.setReturnFormat(JSON)
    results = sparql.query().convert()

    uris = [r["s"]["value"] for r in results["results"]["bindings"]]

    triples = []
    for uri in uris:
        describe_query = f"""
        SELECT ?p ?o WHERE {{
            <{uri}> ?p ?o .
        }}
        """
        sparql.setQuery(describe_query)
        result = sparql.query().convert()
        for r in result["results"]["bindings"]:
            p = r["p"]["value"]
            o = r["o"]["value"]
            triples.append((uri, p, o))

    return triples
