class EventBus:
    """

    sample data structure:
    publisher-subscriber: { event 1: [callable 1, callable 2...callable n]
                            event 2: [callable 1, callable 2...callable n] }

    """

    __instance = None
    __instantiated = False

    SEARCH_STARTED = "<<SearchStarted>>"
    SEARCHING = "<<Searching>>"
    SEARCH_ENDED = "<<SearchEnded>>"

    MOVING = "<<Moving>>"
    CONNECTION_SENDER_ADDED = "<<ConnectionSenderAdded>>"

    NAME_CHANGED = "<<NameChanged>>"
    TEXT_SETTING = "<<TextSetting>>"
    TEXT_SET = "<<TextSet>>"
    UNFOCUS = "<<Unfocus>>"

    NODE_SAVE_NEEDED = "<<NodeSaveNeeded>>"

    CHANGE_POSITION = "<<ChangePosition>>"
    POSITION_CHANGED = "<<PositionChanged>>"

    FIELD_DELETED = "<<FieldDeleted>>"

    def __new__(cls, *args, **kwargs):
        if EventBus.__instance is None: EventBus.__instance = super().__new__(EventBus)
        return EventBus.__instance

    def __init__(self):
        if EventBus.__instantiated: return

        self.publisher_subscribers = {}

        EventBus.__instantiated = True

    def emit(self, event_name: str, *args):
        if event_name not in self.publisher_subscribers: return
        for function_data in self.publisher_subscribers[event_name]:
            if len(args) == 0: function_data["calling_widget"].after(10, function_data["function"])
            else: function_data["calling_widget"].after(10, function_data["function"], *args)

    def connect(self, calling_widget, event_name: str, function: callable):
        if event_name not in self.publisher_subscribers: self.publisher_subscribers[event_name] = []
        self.publisher_subscribers[event_name].append({"function": function, "calling_widget": calling_widget})

    def disconnect(self, calling_widget, event_name: str, function: callable):
        self.publisher_subscribers[event_name].remove({"function": function, "calling_widget": calling_widget})
