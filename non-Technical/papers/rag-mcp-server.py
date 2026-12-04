#!/usr/bin/env python3
"""
RAG MCP Server - Wraps ThesisRAG for semantic search on thesis papers.
"""

import json
import sys
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Add papers directory to path for rag_engine import
sys.path.insert(0, str(Path(__file__).parent))

from rag_engine import ThesisRAG, MODEL_NAME, DB_DIR

# Create MCP server
mcp = FastMCP("rag")

# Initialize RAG engine
rag = ThesisRAG()


@mcp.tool()
def rag_query(query: str, n_results: int = 5) -> str:
    """
    Semantic search on thesis papers.
    
    Args:
        query: Search query text
        n_results: Number of results to return (default: 5)
    
    Returns:
        JSON string with results array containing rank, relevance, filename, title, content, chunk_index
    """
    try:
        results = rag.query(query_text=query, n_results=n_results)
        
        formatted_results = []
        for i, r in enumerate(results, 1):
            formatted_results.append({
                "rank": i,
                "relevance": r.get("relevance", 0),
                "filename": r.get("filename", "unknown"),
                "title": r.get("title", "Unknown"),
                "content": r.get("content", ""),
                "chunk_index": r.get("metadata", {}).get("chunk_index", 0) if isinstance(r.get("metadata"), dict) else 0
            })
        
        return json.dumps({"results": formatted_results})
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def rag_index(force: bool = False) -> str:
    """
    Index/reindex PDF papers.
    
    Args:
        force: Force re-indexing of all papers (default: False)
    
    Returns:
        JSON string with status, indexed count, chunks_added, skipped
    """
    try:
        # Count papers before indexing
        pdf_files = list(Path(__file__).parent.glob("*.pdf"))
        total_papers = len(pdf_files)
        
        # Run indexing
        rag.index_papers(force_reindex=force)
        
        # Get updated stats
        stats = rag.stats()
        
        return json.dumps({
            "status": "success",
            "indexed_count": total_papers,
            "chunks_added": stats.get("total_chunks", 0),
            "skipped": 0 if force else total_papers  # Simplified for MCP response
        })
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def rag_stats() -> str:
    """
    Get collection statistics.
    
    Returns:
        JSON string with total_chunks, total_papers, embedding_model, collection_name, db_path
    """
    try:
        collection = rag.client.get_collection(rag.collection_name)
        total_chunks = collection.count()
        
        # Count unique papers
        data = collection.get()
        unique_papers = set()
        for meta in data["metadatas"]:
            if meta:
                unique_papers.add(meta.get("filename"))
        
        return json.dumps({
            "total_chunks": total_chunks,
            "total_papers": len(unique_papers),
            "embedding_model": MODEL_NAME,
            "collection_name": rag.collection_name,
            "db_path": str(DB_DIR)
        })
    except Exception as e:
        return json.dumps({"error": str(e)})


@mcp.tool()
def rag_paper_info(filename: str) -> str:
    """
    Get metadata for a specific paper.
    
    Args:
        filename: Name of the PDF file
    
    Returns:
        JSON string with filename, title, author, pages, chunks, indexed
    """
    try:
        collection = rag.client.get_collection(rag.collection_name)
        data = collection.get()
        
        # Find paper metadata
        paper_chunks = []
        paper_meta = None
        
        for i, meta in enumerate(data["metadatas"]):
            if meta and meta.get("filename") == filename:
                paper_chunks.append(meta)
                if paper_meta is None:
                    paper_meta = meta
        
        if paper_meta is None:
            return json.dumps({
                "filename": filename,
                "title": None,
                "author": None,
                "pages": None,
                "chunks": 0,
                "indexed": False
            })
        
        return json.dumps({
            "filename": filename,
            "title": paper_meta.get("title", "Unknown"),
            "author": paper_meta.get("author", "Unknown"),
            "pages": paper_meta.get("pages", 0),
            "chunks": len(paper_chunks),
            "indexed": True
        })
    except Exception as e:
        return json.dumps({"error": str(e)})


if __name__ == "__main__":
    mcp.run()