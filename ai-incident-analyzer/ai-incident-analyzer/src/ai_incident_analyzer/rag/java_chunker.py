from tree_sitter import Language, Parser
import tree_sitter_java


JAVA_LANGUAGE = Language(tree_sitter_java.language())
parser = Parser(JAVA_LANGUAGE)

METHOD_TYPES = {
    "method_declaration",
    "constructor_declaration"
}

CLASS_TYPES = {
    "class_declaration",
    "interface_declaration",
    "record_declaration",
    "enum_declaration"
}


def get_class_name(node, source_bytes):

    parent = node.parent

    while parent:
        if parent.type in CLASS_TYPES:
            name_node = parent.child_by_field_name("name")

            if name_node:
                return source_bytes[
                    name_node.start_byte:name_node.end_byte
                ].decode("utf-8")

        parent = parent.parent

    return None


def chunk_java_code(document: dict) -> list[dict]:

    content = document["content"]
    source_bytes = content.encode("utf-8")
    tree = parser.parse(source_bytes)

    chunks = []

    def visit(node):

        if node.type in METHOD_TYPES:

            name_node = node.child_by_field_name("name")

            method_name = (
                source_bytes[
                    name_node.start_byte:name_node.end_byte
                ].decode("utf-8")
                if name_node else None
            )

            class_name = get_class_name(node, source_bytes)

            method_code = source_bytes[
                node.start_byte:node.end_byte
            ].decode("utf-8")

            chunks.append({
                "file_path": document["file_path"],
                "class_name": class_name,
                "method_name": method_name,
                "chunk_type": node.type,
                "start_line": node.start_point.row + 1,
                "end_line": node.end_point.row + 1,
                "content": (
                    f"File: {document['file_path']}\n"
                    f"Class: {class_name}\n"
                    f"Method: {method_name}\n\n"
                    f"{method_code}"
                )
            })

            return

        for child in node.children:
            visit(child)

    visit(tree.root_node)

    # Handle files with no explicit methods or constructors
    if not chunks:
        chunks.append({
            "file_path": document["file_path"],
            "class_name": document["file_name"].removesuffix(".java"),
            "method_name": None,
            "chunk_type": "full_file",
            "start_line": 1,
            "end_line": len(content.splitlines()),
            "content": content
        })

    return chunks