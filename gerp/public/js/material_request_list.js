// GERP Material Request List View Adjustments

frappe.listview_settings['Material Request'] = {
    // This allows us to format specific columns in the list view
    formatters: {
        // Assuming we add a custom 'department' field to Material Request
        department: function(value, df, doc) {
            if (value) {
                // Strip spaces to match our CSS class names
                let safeDeptName = value.replace(/[^a-zA-Z0-9]/g, '');
                let badgeClass = 'badge-dept-' + safeDeptName;
                
                // Return a colored pill badge
                return `<span class="badge ${badgeClass}">${value}</span>`;
            }
            return value;
        }
    }
};
