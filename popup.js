// JS for button to generate calendar
// Let the content load before adding the button
chrome.runtime.onMessage.addListener((message) => {
    if (message.type === "SSR_REQUEST_DETECTED") {
        addGenerateButton();
    }
});