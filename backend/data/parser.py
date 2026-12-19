import json
from tkinter import *
from tkinter import messagebox
from frontend.functionals.functional import Functional
from frontend.containers.node import Node
from frontend.containers.standard_node import StandardNode
from frontend.fields.node_name import NodeName
from frontend.fields.text_field import TextField
from frontend.fields.connection_sender import ConnectionSender


class Parser:
    """
    class that converts a given tkinter widget/widgets into a dictionary that represents it.
    """
    def __init__(self):
        pass

    @staticmethod
    def convert_node_to_dictionary(node):
        final_dict = {
            "position": [node.x, node.y],
            "identifier": node.get_identifier()
        }

        for field in node.winfo_children():
            if type(field) is TextField:
                final_dict[field.get_id()] = {"data": field.get_data(), "type": "text_field"}

            if type(field) is ConnectionSender:
                final_dict[field.get_id()] = {"data": field.get_connected_node_identifier(), "type": "connection_sender"}

        return final_dict

    @staticmethod
    def convert_collection_to_dictionary(collection):
        main_dict = {}

        for child in collection:
            node_dict = Parser.convert_node_to_dictionary(child)
            main_dict[child.get_name()] = node_dict

        return main_dict

    @staticmethod
    def convert_dictionary_to_collection(dictionary, collection):
        maximum_number_of_nodes = 0
        current_nodes = []

        for node_name in dictionary:
            position = dictionary[node_name]["position"]
            identifier = dictionary[node_name]["identifier"]

            new_node = StandardNode(collection, x=position[0], y=position[1])
            new_node.set_name(node_name)
            new_node.set_identifier(identifier)

            for field in dictionary[node_name]:
                if field == "position" or field == "identifier": continue

                if dictionary[node_name][field]["type"] == "text_field":
                    text = dictionary[node_name][field]["data"]
                    text_field = TextField(new_node, text_id=field, text=text)
                    new_node.add_field(text_field)

                if dictionary[node_name][field]["type"] == "connection_sender":
                    connected_node = dictionary[node_name][field]["data"]
                    connected_id = dictionary[str(connected_node)]["identifier"]
                    connection_sender = ConnectionSender(
                        master=new_node,
                        connected_node_name=connected_node,
                        current_connected_node_id=connected_id
                    )
                    new_node.add_field(connection_sender)

                    connection_sender.bind("<<Searching>>", collection.draw_searching_line)
                    connection_sender.bind("<<SearchEnded>>", collection.draw_connecting_lines)

            maximum_number_of_nodes += 1
            current_nodes.append(new_node)
            collection.register_node(new_node)

        collection.set_number_of_nodes(maximum_number_of_nodes)
