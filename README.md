

A lightweight and efficient Python tool designed to scan Minecraft log files (`latest.log`, `debug.log`) and extract all loaded `.jar` (mod) file names. It automatically exports the results to a text file and sends them to a Discord Webhook.


* **Smart Extraction:** Uses advanced Regex to find `.jar` files even within complex log paths.
* **Clean Output:** Automatically strips directory paths and metadata, leaving only the clean filename 
* **Discord Integration:** Sends the list of found mods directly to your specified Discord Webhook.
* **User Friendly:** English console interface with colored logs for better readability.
* **Crash Protection:** Built-in mechanisms to prevent the window from closing on errors.

