import pandas as pd

class SmartWarehouseAgent:
    def __init__(self, data_file):
        self.inventory_data = pd.read_csv(data_file)
        self.known_commands = {
            "inventory consolidation": self.consolidate_inventory,
            "abc prioritization": self.prioritize_abc,
            "slow-moving items": self.identify_slow_movers,
            "space utilization": self.check_space_utilization,
        }

    def process_query(self, query):
        query = query.lower()
        if "human" in query or "redirect" in query:
            return "Redirecting to human support. Please provide details of your query."
        for command, action in self.known_commands.items():
            if command in query:
                return action()
        if "sku" in query:
            sku_list = [item for item in query.split() if "sku" in item]
            if sku_list:
                return self.get_sku_details(sku_list)
        return "I don't have enough information to answer that. Would you like me to redirect you to a human agent? (yes/no)"

    def get_sku_details(self, skus):
        response = ""
        for sku in skus:
            sku_info = self.inventory_data[self.inventory_data['SKU'].str.lower() == sku.lower()]
            if not sku_info.empty:
                info = sku_info.iloc[0]
                response += (
                    f"SKU: {info['SKU']}\n"
                    f"Description: {info['Description']}\n"
                    f"Current Location: {info['Current_Location']}\n"
                    f"Demand Category: {info['Demand_Category']}\n"
                    f"Storage Zone: {info['Storage_Zone']}\n\n"
                )
            else:
                response += f"SKU '{sku}' not found in the inventory.\n\n"
        return response

    def consolidate_inventory(self):
        fragmented_items = self.inventory_data[self.inventory_data.groupby('Description')['SKU'].transform('count') > 1]
        if not fragmented_items.empty:
            return f"Found the following fragmented items that could be consolidated:\n{fragmented_items[['SKU', 'Description', 'Current_Location']].to_string(index=False)}"
        return "No fragmented inventory found."

    def prioritize_abc(self):
        a_items = self.inventory_data[self.inventory_data['Demand_Category'] == 'A']
        b_items = self.inventory_data[self.inventory_data['Demand_Category'] == 'B']
        c_items = self.inventory_data[self.inventory_data['Demand_Category'] == 'C']
        return (
            f"**ABC Prioritization Summary:**\n"
            f"High-Value (A) Items: {len(a_items)} items. Should be in prime, accessible locations.\n"
            f"Moderate-Value (B) Items: {len(b_items)} items. Should be in a moderately accessible location.\n"
            f"Low-Value (C) Items: {len(c_items)} items. Can be stored in less accessible zones."
        )

    def identify_slow_movers(self):
        slow_movers = self.inventory_data[self.inventory_data['Demand_Category'] == 'C']
        if not slow_movers.empty:
            return f"The following SKUs are identified as slow-moving (Category C):\n{slow_movers[['SKU', 'Description']].to_string(index=False)}"
        return "No slow-moving items found based on the current data."

    def check_space_utilization(self):
        total_slots = 200
        used_slots = len(self.inventory_data)
        utilization_rate = (used_slots / total_slots) * 100
        return f"The current space utilization rate is {utilization_rate:.2f}%. We have used {used_slots} out of {total_slots} available slots."
