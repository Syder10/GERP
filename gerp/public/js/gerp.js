// GERP Global JS: Injects Department UI Themes

frappe.ready(function() {
    // Only run for logged-in users
    if (frappe.session.user !== 'Guest') {
        
        // Fetch the user's department from their linked Employee record
        frappe.db.get_list('Employee', {
            filters: { user_id: frappe.session.user, status: 'Active' },
            fields: ['department'],
            limit: 1
        }).then(res => {
            if (res && res.length > 0 && res[0].department) {
                let dept = res[0].department;
                
                // Strip spaces and special characters for the CSS class name
                // e.g. "Quality Control" -> "QualityControl"
                let safeDeptName = dept.replace(/[^a-zA-Z0-9]/g, '');
                let themeClass = 'theme-dept-' + safeDeptName;
                
                // Add the class to the body to trigger our custom CSS variables
                $('body').addClass(themeClass);
            }
        });
    }
});
