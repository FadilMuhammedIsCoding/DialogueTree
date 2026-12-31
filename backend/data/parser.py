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

    type_data_dict = {value: key for key, value in type_dict.items()}

    @staticmethod
    def convert_node_to_dictionary(node):
        final_dict = {
            "position": [node.x, node.y],
            "name": node.get_name()
        }

        for field in node.pack_slaves():
            if not isinstance(field, Field): continue
            final_dict[str(field.get_id())] = {
                "data": str(field.get_data()) if field.get_data() is not None else None,
                "type": Parser.type_dict[type(field)]
            }

        return final_dict

    @staticmethod
    def convert_dictionary_to_node(node_id, main_file, node_dict, collection):
        position = node_dict["position"]
        name = node_dict["name"]

        new_node = StandardNode(collection, x=position[0], y=position[1])
        new_node.set_name(name)
        new_node.set_identifier(node_id)

        for field in node_dict:
            if "type" not in node_dict[field]: continue

            type_data = node_dict[field]["type"]
            identifier = field
            data = node_dict[field]["data"]

            field = Parser.type_data_dict[type_data](new_node)
            field.set_id_and_data(identifier, data)

            if isinstance(field, ConnectionSender) and data is not None:
                field.set_connected_node_name(main_file[data]["name"])

            new_node.add_field(field)
            new_node.register_field(field)

        return new_node

    @staticmethod
    def convert_collection_to_dictionary(collection):
        main_dict = {}

        for child in collection:
            node_dict = Parser.convert_node_to_dictionary(child)
            main_dict[child.get_identifier()] = node_dict

        return main_dict

    @staticmethod
    def convert_dictionary_to_collection(dictionary, collection):
        maximum_number_of_nodes = 0
        current_nodes = []

        for node_id in dictionary:
            new_node = Parser.convert_dictionary_to_node(node_id, dictionary, dictionary[node_id], collection)

            if maximum_number_of_nodes < int(node_id): maximum_number_of_nodes = int(node_id)
            current_nodes.append(new_node)
            collection.register_node(new_node)

        collection.set_number_of_nodes(maximum_number_of_nodes)
