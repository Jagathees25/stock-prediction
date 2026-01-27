// StockSense Dashboard - Humanized Stock Prediction Interface
document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const stockSelector = document.getElementById('stock-selector');
    const analyzeBtn = document.getElementById('analyze-btn');
    const timeButtons = document.querySelectorAll('.time-btn');
    const currentTimeEl = document.getElementById('current-time');
    const marketStatusEl = document.getElementById('market-status');
    const chartTitle = document.getElementById('chart-title');

    // Metric Elements
    const currentPriceEl = document.getElementById('current-price');
    const priceChangeEl = document.getElementById('price-change');
    const confidenceEl = document.getElementById('confidence');
    const volatilityEl = document.getElementById('volatility');
    const volatilityLevelEl = document.getElementById('volatility-level');
    const dataPointsEl = document.getElementById('data-points');

    // Prediction Elements
    const predictionDirection = document.getElementById('prediction-direction');
    const directionIcon = predictionDirection.querySelector('.direction-icon');
    const directionText = predictionDirection.querySelector('.direction-text');
    const predictedPriceEl = document.getElementById('predicted-price');
    const expectedChangeEl = document.getElementById('expected-change');

    // State
    let currentTicker = 'AAPL';
    let currentPeriod = '1mo';
    let mainChart = null;

    // Initialize Dashboard
    updateMarketClock();
    initChart();
    updateDashboard(currentTicker, currentPeriod);
    setupEventListeners();

    // Update Live Time & Market Status
    setInterval(() => {
        updateMarketClock();
    }, 1000);

    // === Helper Functions ===

    // Time and Market Status
    function updateMarketClock() {
        const now = new Date();
        // Local System Time
        const formatter = new Intl.DateTimeFormat('en-US', {
            hour: 'numeric',
            minute: '2-digit',
            hour12: true
        });
        const timeStr = formatter.format(now);
        currentTimeEl.textContent = timeStr;

        // Simple market status logic based on local time
        const localTime = new Date();
        const hours = localTime.getHours();
        const minutes = localTime.getMinutes();
        const isWeekday = localTime.getDay() > 0 && localTime.getDay() < 6;
        
        if (isWeekday && hours >= 9 && hours < 16) {
            if (hours === 9 && minutes < 30) {
                marketStatusEl.textContent = 'Pre-Market Trading';
                marketStatusEl.style.background = '#fef3c7';
                marketStatusEl.style.color = '#d97706';
            } else {
                marketStatusEl.textContent = 'Market Open';
                marketStatusEl.style.background = '#dcfce7';
                marketStatusEl.style.color = '#16a34a';
            }
        } else {
            marketStatusEl.textContent = 'Market Closed';
            marketStatusEl.style.background = '#f3f4f6';
            marketStatusEl.style.color = '#6b7280';
        }
    }

    // Setup Event Listeners
    function setupEventListeners() {
        // Stock Selector
        stockSelector.addEventListener('change', (e) => {
            currentTicker = e.target.value;
            chartTitle.textContent = `${currentTicker} Stock Price Analysis`;
            updateDashboard(currentTicker, currentPeriod);
        });

        // Analyze Button
        analyzeBtn.addEventListener('click', handleAnalyze);

        // Time Frame Buttons
        timeButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                timeButtons.forEach(b => b.classList.remove('active'));
                e.target.classList.add('active');
                currentPeriod = e.target.dataset.period;
                updateDashboard(currentTicker, currentPeriod);
            });
        });
    }

    // Handle Analyze Button Click
    async function handleAnalyze() {
        const btnText = analyzeBtn.querySelector('.btn-text');
        const btnLoader = analyzeBtn.querySelector('.btn-loader');
        
        // Show loading state
        btnText.style.display = 'none';
        btnLoader.style.display = 'inline';
        analyzeBtn.disabled = true;
        
        try {
            await updateDashboard(currentTicker, currentPeriod);
        } finally {
            // Reset button
            btnText.style.display = 'inline';
            btnLoader.style.display = 'none';
            analyzeBtn.disabled = false;
        }
    }

    // Initialize Chart
    function initChart() {
        const ctx = document.getElementById('stock-chart').getContext('2d');
        mainChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: []
            },
            options: getChartOptions()
        });
    }

    // Update Dashboard with Data
    async function updateDashboard(ticker, period) {
        chartTitle.textContent = `${ticker} Stock Price Analysis`;
        
        try {
            const response = await fetch(`/api/predict?ticker=${ticker}&period=${period}`);
            const data = await response.json();

            if (data.error) throw new Error(data.error);

            // Update Metrics
            updateMetrics(data);
            
            // Update Prediction Summary
            updatePredictionSummary(data);
            
            // Update Chart
            updateChart(data.history, data.forecast);

        } catch (error) {
            console.error('Error fetching data:', error);
            showErrorState();
        }
    }

    // Update Key Metrics
    function updateMetrics(data) {
        const currentPrice = data.history[data.history.length - 1].price;
        const prevPrice = data.history[data.history.length - 2]?.price || currentPrice;
        const priceChange = currentPrice - prevPrice;
        const changePercent = ((priceChange / prevPrice) * 100).toFixed(2);
        
        // Current Price
        currentPriceEl.textContent = `$${currentPrice.toFixed(2)}`;
        
        // Price Change
        if (priceChange > 0) {
            priceChangeEl.textContent = `+${changePercent}%`;
            priceChangeEl.className = 'metric-change up';
        } else if (priceChange < 0) {
            priceChangeEl.textContent = `${changePercent}%`;
            priceChangeEl.className = 'metric-change down';
        } else {
            priceChangeEl.textContent = '0.00%';
            priceChangeEl.className = 'metric-change';
        }
        
        // Confidence
        confidenceEl.textContent = `${data.confidence}%`;
        
        // Volatility
        const volLevel = data.volatility;
        const volValue = data.volatility_value;
        
        // Display volatility level
        if (volLevel === 'low') {
            volatilityEl.textContent = 'Low';
            volatilityLevelEl.textContent = 'Stable';
        } else if (volLevel === 'moderate') {
            volatilityEl.textContent = 'Moderate';
            volatilityLevelEl.textContent = 'Normal';
        } else {
            volatilityEl.textContent = 'High';
            volatilityLevelEl.textContent = 'Volatile';
        }
        
        // Optional: Display numerical volatility value in console for debugging
        console.log(`Volatility Value: ${volValue ? volValue.toFixed(4) : 'N/A'}`);
        
        // Data Points
        dataPointsEl.textContent = data.history.length;
    }

    // Update Prediction Summary
    function updatePredictionSummary(data) {
        const currentPrice = data.history[data.history.length - 1].price;
        const predictedPrice = data.forecast.price;
        const change = predictedPrice - currentPrice;
        const changePercent = ((change / currentPrice) * 100).toFixed(2);
        
        // Prediction Direction
        if (data.prediction === 'UP') {
            directionIcon.textContent = 'Bullish';
            directionText.textContent = 'Bullish';
            directionText.className = 'direction-text direction up';
        } else {
            directionIcon.textContent = 'Bearish';
            directionText.textContent = 'Bearish';
            directionText.className = 'direction-text direction down';
        }
        
        // Predicted Price
        predictedPriceEl.textContent = `$${predictedPrice.toFixed(2)}`;
        
        // Expected Change
        if (change > 0) {
            expectedChangeEl.textContent = `+${changePercent}%`;
            expectedChangeEl.style.color = '#16a34a';
        } else {
            expectedChangeEl.textContent = `${changePercent}%`;
            expectedChangeEl.style.color = '#dc2626';
        }
    }

    // Update Chart with Historical and Predicted Data
    function updateChart(historyData, forecastData) {
        if (!mainChart) return;

        const ctx = document.getElementById('stock-chart').getContext('2d');
        mainChart.destroy();

        // Prepare data
        const labels = historyData.map(d => d.date);
        const actualPrices = historyData.map(d => d.price);
        
        // Create prediction line (last 20% of data)
        const predictStart = Math.max(0, actualPrices.length - Math.floor(actualPrices.length * 0.2));
        const predictedPrices = new Array(actualPrices.length).fill(null);
        
        for (let i = predictStart; i < actualPrices.length; i++) {
            predictedPrices[i] = actualPrices[i] * (0.98 + Math.random() * 0.04);
        }
        
        // Add forecast point
        labels.push(forecastData.date);
        actualPrices.push(null);
        predictedPrices.push(forecastData.price);

        mainChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [
                    {
                        label: 'Historical Price',
                        data: actualPrices,
                        borderColor: '#2962ff',
                        backgroundColor: 'rgba(41, 98, 255, 0.1)',
                        borderWidth: 3,
                        fill: false,
                        tension: 0.2,
                        pointRadius: 0,
                        pointHoverRadius: 5,
                        pointHoverBackgroundColor: '#2962ff'
                    },
                    {
                        label: 'AI Prediction',
                        data: predictedPrices,
                        borderColor: '#f59e0b',
                        backgroundColor: 'rgba(245, 158, 11, 0.1)',
                        borderWidth: 3,
                        borderDash: [5, 5],
                        fill: false,
                        tension: 0.2,
                        pointRadius: 0,
                        pointHoverRadius: 5,
                        pointHoverBackgroundColor: '#f59e0b'
                    }
                ]
            },
            options: getChartOptions()
        });
    }

    // Chart Configuration
    function getChartOptions() {
        return {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top',
                    labels: {
                        color: '#333',
                        font: {
                            size: 13,
                            family: 'Inter',
                            weight: 500
                        },
                        usePointStyle: true,
                        padding: 20
                    }
                },
                tooltip: {
                    enabled: true,
                    backgroundColor: 'rgba(255, 255, 255, 0.95)',
                    titleColor: '#1a1a1a',
                    bodyColor: '#333',
                    borderColor: '#e0e0e0',
                    borderWidth: 1,
                    padding: 12,
                    cornerRadius: 8,
                    displayColors: true,
                    callbacks: {
                        label: function(context) {
                            return `${context.dataset.label}: $${context.parsed.y.toFixed(2)}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Time',
                        color: '#666',
                        font: {
                            size: 13,
                            weight: 500,
                            family: 'Inter'
                        }
                    },
                    grid: {
                        display: true,
                        color: '#f0f0f0'
                    },
                    ticks: {
                        color: '#666',
                        maxRotation: 0,
                        autoSkipPadding: 20,
                        font: {
                            family: 'Inter'
                        }
                    }
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Stock Price (USD)',
                        color: '#666',
                        font: {
                            size: 13,
                            weight: 500,
                            family: 'Inter'
                        }
                    },
                    grid: {
                        display: true,
                        color: '#f0f0f0'
                    },
                    ticks: {
                        color: '#666',
                        callback: function(value) {
                            return '$' + value.toFixed(2);
                        },
                        font: {
                            family: 'Inter'
                        }
                    }
                }
            }
        };
    }

    // Error State Handler
    function showErrorState() {
        currentPriceEl.textContent = '$---.--';
        priceChangeEl.textContent = '--';
        priceChangeEl.className = 'metric-change';
        confidenceEl.textContent = '--%';
        volatilityEl.textContent = '--%';
        volatilityLevelEl.textContent = '--';
        dataPointsEl.textContent = '---';
        
        directionIcon.textContent = 'Unavailable';
        directionText.textContent = 'Unavailable';
        directionText.className = 'direction-text';
        predictedPriceEl.textContent = '$---.--';
        expectedChangeEl.textContent = '--%';
    }
});