"""CLI for RAG operations: index, query, stats."""
from __future__ import annotations

import argparse
import json
import sys


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(prog="rag", description="RAG engine CLI")
    sub = parser.add_subparsers(dest="command")

    # index
    p_index = sub.add_parser("index", help="Index PDF papers into ChromaDB")
    p_index.add_argument("--force", action="store_true", help="Force re-index (clears collection)")
    p_index.add_argument("--collection", type=str, default=None)

    # query
    p_query = sub.add_parser("query", help="Semantic search")
    p_query.add_argument("query_text", type=str, nargs="+", help="Search query")
    p_query.add_argument("-n", "--n-results", type=int, default=5)
    p_query.add_argument("--collection", type=str, default=None)

    # stats
    p_stats = sub.add_parser("stats", help="Collection statistics")
    p_stats.add_argument("--collection", type=str, default=None)

    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Lazy import to keep CLI startup fast
    from .config import DEFAULT_COLLECTION
    from .engine import RAGEngine

    collection = args.collection or DEFAULT_COLLECTION
    rag = RAGEngine(collection_name=collection)

    if args.command == "index":
        result = rag.index_papers(force_reindex=args.force)
        print(json.dumps(result, indent=2))

    elif args.command == "query":
        query = " ".join(args.query_text)
        results = rag.query(query, n_results=args.n_results)
        for i, r in enumerate(results, 1):
            print(f"\n{'='*60}")
            print(f"[{i}] {r['filename']}  (relevance: {r['relevance']:.4f})")
            print(f"    Title: {r.get('title', 'N/A')}")
            print(f"    {r['content'][:300]}...")

    elif args.command == "stats":
        stats = rag.stats()
        print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
