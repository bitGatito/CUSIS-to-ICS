chrome.webRequest.onCompleted.addListener(
    (details) => {
        // Check for both SSR file (class schedule) and PS_CHART file (exam timetable)
        const isSSRFile = /ssr_manage_classes_js_min_1\.js/i.test(details.url);
        const isExamFile = /ps_chart_dvt_js_min_1\.js/i.test(details.url);

        if ((isSSRFile || isExamFile) && details.statusCode === 200) {
            // Send message to content script in the tab
            chrome.tabs.sendMessage(details.tabId, {
                type: isSSRFile ? "SSR_REQUEST_DETECTED" : "EXAM_REQUEST_DETECTED",
                url: details.url
            });
        }
    },
    {
        urls: ["https://cusis.cuhk.edu.hk/*"]
    }
);