// Granite-4.0 WebUI Frontend Logic

class GraniteWebUI {
    constructor() {
        this.messages = [];
        this.isGenerating = false;
        this.apiBase = window.location.origin;

        // Initialize
        this.init();
    }

    init() {
        this.setupElements();
        this.setupEventListeners();
        this.loadModelInfo();
        this.checkHealth();
    }

    setupElements() {
        // Chat elements
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendButton = document.getElementById('sendButton');
        this.sendButtonText = document.getElementById('sendButtonText');

        // Control elements
        this.temperatureSlider = document.getElementById('temperature');
        this.topPSlider = document.getElementById('topP');
        this.topKSlider = document.getElementById('topK');
        this.maxTokensSlider = document.getElementById('maxTokens');
        this.repPenaltySlider = document.getElementById('repPenalty');
        this.streamingCheckbox = document.getElementById('streaming');

        // Value displays
        this.tempValue = document.getElementById('tempValue');
        this.topPValue = document.getElementById('topPValue');
        this.topKValue = document.getElementById('topKValue');
        this.maxTokensValue = document.getElementById('maxTokensValue');
        this.repPenaltyValue = document.getElementById('repPenaltyValue');

        // Action buttons
        this.clearChatButton = document.getElementById('clearChat');
        this.reloadModelButton = document.getElementById('reloadModel');

        // Model info
        this.modelStatus = document.getElementById('modelStatus');
        this.modelName = document.getElementById('modelName');
        this.modelDevice = document.getElementById('modelDevice');
        this.modelParams = document.getElementById('modelParams');
    }

    setupEventListeners() {
        // Send message
        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        // Sliders
        this.temperatureSlider.addEventListener('input', (e) => {
            this.tempValue.textContent = e.target.value;
        });
        this.topPSlider.addEventListener('input', (e) => {
            this.topPValue.textContent = e.target.value;
        });
        this.topKSlider.addEventListener('input', (e) => {
            this.topKValue.textContent = e.target.value;
        });
        this.maxTokensSlider.addEventListener('input', (e) => {
            this.maxTokensValue.textContent = e.target.value;
        });
        this.repPenaltySlider.addEventListener('input', (e) => {
            this.repPenaltyValue.textContent = e.target.value;
        });

        // Actions
        this.clearChatButton.addEventListener('click', () => this.clearChat());
        this.reloadModelButton.addEventListener('click', () => this.reloadModel());
    }

    async checkHealth() {
        try {
            const response = await fetch(`${this.apiBase}/api/health`);
            const data = await response.json();

            if (data.model_loaded) {
                this.updateModelStatus('ready', 'Model Ready');
            } else {
                this.updateModelStatus('error', 'Model Not Loaded');
            }
        } catch (error) {
            console.error('Health check failed:', error);
            this.updateModelStatus('error', 'Connection Error');
        }
    }

    async loadModelInfo() {
        try {
            const response = await fetch(`${this.apiBase}/api/model/info`);
            const data = await response.json();

            if (data.info) {
                this.modelName.textContent = data.info.model_name.split('/').pop();
                this.modelDevice.textContent = data.info.device.toUpperCase();
                this.modelParams.textContent = this.formatNumber(data.info.parameters);
            }
        } catch (error) {
            console.error('Failed to load model info:', error);
        }
    }

    updateModelStatus(status, text) {
        const indicator = this.modelStatus.querySelector('.status-indicator');
        indicator.className = `status-indicator ${status}`;
        this.modelStatus.childNodes[2].textContent = text;
    }

    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message || this.isGenerating) return;

        // Add user message
        this.addMessage('user', message);
        this.messageInput.value = '';
        this.isGenerating = true;
        this.updateSendButton(true);

        // Get parameters
        const params = this.getGenerationParams();
        params.messages = this.messages;

        try {
            if (this.streamingCheckbox.checked) {
                await this.sendStreamingRequest(params);
            } else {
                await this.sendNormalRequest(params);
            }
        } catch (error) {
            console.error('Error sending message:', error);
            this.addMessage('assistant', `Error: ${error.message}`);
        } finally {
            this.isGenerating = false;
            this.updateSendButton(false);
        }
    }

    async sendNormalRequest(params) {
        const response = await fetch(`${this.apiBase}/api/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(params),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        this.addMessage('assistant', data.message);
    }

    async sendStreamingRequest(params) {
        const response = await fetch(`${this.apiBase}/api/chat/stream`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(params),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        // Add empty assistant message
        const messageElement = this.addMessage('assistant', '', true);
        const contentElement = messageElement.querySelector('.message-content');
        let fullResponse = '';

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        try {
            while (true) {
                const { value, done } = await reader.read();
                if (done) break;

                const chunk = decoder.decode(value);
                const lines = chunk.split('\n');

                for (const line of lines) {
                    if (line.startsWith('data: ')) {
                        try {
                            const data = JSON.parse(line.slice(6));
                            if (data.error) {
                                throw new Error(data.error);
                            }
                            if (data.chunk) {
                                fullResponse += data.chunk;
                                contentElement.textContent = fullResponse;
                                this.scrollToBottom();
                            }
                            if (data.done) {
                                // Update message in history
                                this.messages[this.messages.length - 1].content = fullResponse;
                            }
                        } catch (e) {
                            if (e instanceof SyntaxError) continue;
                            throw e;
                        }
                    }
                }
            }
        } catch (error) {
            contentElement.textContent = `Error: ${error.message}`;
            throw error;
        }
    }

    addMessage(role, content, skipHistory = false) {
        // Add to history
        if (!skipHistory) {
            this.messages.push({ role, content });
        }

        // Remove welcome message if it exists
        const welcomeMsg = this.chatMessages.querySelector('.welcome-message');
        if (welcomeMsg) {
            welcomeMsg.remove();
        }

        // Create message element
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${role}`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.textContent = role === 'user' ? 'U' : 'G';

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';
        contentDiv.textContent = content;

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(contentDiv);

        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();

        return messageDiv;
    }

    getGenerationParams() {
        return {
            temperature: parseFloat(this.temperatureSlider.value),
            top_p: parseFloat(this.topPSlider.value),
            top_k: parseInt(this.topKSlider.value),
            max_tokens: parseInt(this.maxTokensSlider.value),
            repetition_penalty: parseFloat(this.repPenaltySlider.value),
            stream: this.streamingCheckbox.checked,
        };
    }

    updateSendButton(isGenerating) {
        if (isGenerating) {
            this.sendButton.disabled = true;
            this.sendButtonText.textContent = 'Generating...';
        } else {
            this.sendButton.disabled = false;
            this.sendButtonText.textContent = 'Send';
        }
    }

    clearChat() {
        if (confirm('Are you sure you want to clear the chat history?')) {
            this.messages = [];
            this.chatMessages.innerHTML = `
                <div class="welcome-message">
                    <h2>Welcome to Granite-4.0 WebUI</h2>
                    <p>Start a conversation with IBM's Granite-4.0-H-1B model.</p>
                    <div class="features">
                        <div class="feature">
                            <strong>1.5B Parameters</strong>
                            <small>Efficient hybrid architecture</small>
                        </div>
                        <div class="feature">
                            <strong>128K Context</strong>
                            <small>Long conversation support</small>
                        </div>
                        <div class="feature">
                            <strong>Multi-lingual</strong>
                            <small>12 languages supported</small>
                        </div>
                    </div>
                </div>
            `;
        }
    }

    async reloadModel() {
        if (!confirm('Reload the model? This may take a few minutes.')) return;

        this.updateModelStatus('loading', 'Reloading...');

        try {
            const response = await fetch(`${this.apiBase}/api/model/reload`, {
                method: 'POST',
            });

            if (!response.ok) {
                throw new Error('Failed to reload model');
            }

            const data = await response.json();
            this.updateModelStatus('ready', 'Model Ready');
            await this.loadModelInfo();

            alert('Model reloaded successfully!');
        } catch (error) {
            console.error('Error reloading model:', error);
            this.updateModelStatus('error', 'Reload Failed');
            alert(`Failed to reload model: ${error.message}`);
        }
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }

    formatNumber(num) {
        if (num >= 1e9) {
            return (num / 1e9).toFixed(2) + 'B';
        } else if (num >= 1e6) {
            return (num / 1e6).toFixed(2) + 'M';
        } else if (num >= 1e3) {
            return (num / 1e3).toFixed(2) + 'K';
        }
        return num.toString();
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new GraniteWebUI();
});
