chrome.webRequest.onCompleted.addListener(
    (details) => {
        // More flexible check - case insensitive and broader path matching
        const isSSRFile = /ssr_manage_classes_js_min_1\.js/i.test(details.url);

        if (isSSRFile) {

            if (details.statusCode === 200) {

                // Send message to content script in the tab
                chrome.tabs.sendMessage(details.tabId, {
                    type: "SSR_REQUEST_DETECTED",
                    url: details.url
                });

                // Your "return true" equivalent happens here
            }
        }
    },
    {
        urls: ["https://cusis.cuhk.edu.hk/*"]
    }
);