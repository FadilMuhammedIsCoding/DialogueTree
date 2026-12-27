from frontend.containers.standard_node import StandardNode
from frontend.fields.text_field import TextField
from frontend.fields.connection_sender import ConnectionSender
from frontend.fields.image_container import ImageContainer
from frontend.fields.field import Field


class Parser:
    """
    class that converts a given tkinter widget/widgets into a dictionary that represents it.
    """

    type_dict = {
        TextField: "text_field",
        ConnectionSender: "connection_sender",
        ImageContainer: "image_container"
    }

    @staticmethod
    def convert_node_to_dictionary(node):
        final_dict = {
            "position": [node.x, node.y],
            "identifier": node.get_identifier()
        }

        for field in node.pack_slaves():
            if not isinstance(field, Field): continue
            final_dict[field.get_id()] = {"data": field.get_data(), "type": Parser.type_dict[type(field)]}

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
                    new_node.register_field(text_field)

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
                    new_node.register_field(connection_sender)

            if maximum_number_of_nodes < int(identifier): maximum_number_of_nodes = int(identifier)
            current_nodes.append(new_node)
            collection.register_node(new_node)

        collection.set_number_of_nodes(maximum_number_of_nodes)
