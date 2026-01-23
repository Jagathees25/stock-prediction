// StockView Main Application Logic

document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const stockSelector = document.getElementById('stock-selector');
    const predictBtn = document.getElementById('predict-btn');
    const displayTicker = document.getElementById('display-ticker');
    const lastPriceEl = document.getElementById('last-price');

    // Prediction & Tech Ratings
    const predictionBadge = document.getElementById('prediction-badge');
    const forecastDir = document.getElementById('forecast-direction');
    const forecastConf = document.getElementById('forecast-confidence');
    const forecastPrice = document.getElementById('forecast-price');
    
    // Technicals
    const techRSI = document.getElementById('tech-rsi');
    const techMACD = document.getElementById('tech-macd');
    const techSignal = document.getElementById('tech-signal');

    // Volatility
    const volatilityBar = document.getElementById('volatility-bar');
    const volatilityText = document.getElementById('volatility-text');

    // Ticker
    const tickerFeed = document.getElementById('ticker-feed');

    // State
    let currentTicker = 'AAPL';
    let currentPeriod = '1mo';

    // Chart Instance
    let stockChart = null;

    // Initialize
    initChart();
    updateDashboard(currentTicker, currentPeriod);
    fetchTickerFeed(); // Get marquee data

    // Event Listeners
    stockSelector.addEventListener('change', (e) => {
        currentTicker = e.target.value;
        updateDashboard(currentTicker, currentPeriod);
    });

    // Time Interval Selectors
    document.querySelectorAll('.time-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            // Update active state
            document.querySelectorAll('.time-btn').forEach(b => b.classList.remove('active'));
            e.target.classList.add('active');

            // Update state
            currentPeriod = e.target.dataset.period;

            // Fetch new data
            updateDashboard(currentTicker, currentPeriod);
        });
    });

    predictBtn.addEventListener('click', () => {
        predictBtn.textContent = 'Analyzing...';
        predictBtn.style.opacity = '0.7';

        // Simulating processing delay for professional feel
        setTimeout(() => {
            updateDashboard(currentTicker, currentPeriod);
            predictBtn.textContent = 'Run Analysis';
            predictBtn.style.opacity = '1';
        }, 500);
    });

    // Functions
    async function updateDashboard(ticker, period) {
        displayTicker.textContent = ticker;

        try {
            // Fetch prediction data
            const response = await fetch(`/api/predict?ticker=${ticker}&period=${period}`);
            const data = await response.json();

            if (data.error) throw new Error(data.error);

            // Update Price Display
            const currentPrice = data.history[data.history.length - 1].price;
            lastPriceEl.textContent = currentPrice.toFixed(2);

            // Update Forecast UI
            updateForecastUI(data.prediction, data.confidence, data.forecast.price);
            
            // Update Technicals
            if (data.technicals) {
                techRSI.textContent = data.technicals.rsi;
                techMACD.textContent = data.technicals.macd;
                techSignal.textContent = data.technicals.signal;
            }

            // Update Volatility Meter
            updateVolatility(data.volatility);

            // Update Chart
            updateChart(data.history, data.forecast);

        } catch (error) {
            console.error('Error fetching data:', error);
            // Fallback for demo if backend isn't ready
            simulateData(ticker);
        }
    }

    function updateForecastUI(direction, confidence, price) {
        // Tech Rating Badge
        if (direction === 'UP') {
            predictionBadge.textContent = 'STRONG BUY';
            predictionBadge.className = 'prediction-badge badge-up';

            forecastDir.textContent = 'BULLISH';
            forecastDir.style.color = '#089981'; // Green
        } else {
            predictionBadge.textContent = 'STRONG SELL';
            predictionBadge.className = 'prediction-badge badge-down';

            forecastDir.textContent = 'BEARISH';
            forecastDir.style.color = '#f23645'; // Red
        }

        forecastConf.textContent = `${confidence}%`;
        forecastPrice.textContent = `$${price}`;
    }

    function updateVolatility(level) {
        // level: low, moderate, high
        let width = '50%';
        let color = '#d1d4dc'; // default text color

        switch (level) {
            case 'high':
                width = '90%';
                color = '#f23645'; // Red
                volatilityText.textContent = 'HIGH';
                break;
            case 'moderate':
                width = '50%';
                color = '#ffa726'; // Orange
                volatilityText.textContent = 'MODERATE';
                break;
            default: // low
                width = '20%';
                color = '#089981'; // Green
                volatilityText.textContent = 'LOW';
                break;
        }

        volatilityBar.style.width = width;
        volatilityBar.style.backgroundColor = color;
        volatilityText.style.color = color;
    }

    async function fetchTickerFeed() {
        try {
            const response = await fetch('/api/ticker');
            const data = await response.json();

            tickerFeed.innerHTML = ''; // Clear loading

            data.forEach(item => {
                const div = document.createElement('div');
                div.className = 'ticker-item';

                const changeClass = item.direction === 'UP' ? 'text-up' : 'text-down';
                const arrow = item.direction === 'UP' ? '▲' : '▼';

                div.innerHTML = `
                    <span style="font-weight:600">${item.symbol}</span> 
                    <span class="${changeClass}">${item.price} ${arrow} ${Math.abs(item.change)}%</span>
                `;
                tickerFeed.appendChild(div);
            });

        } catch (e) {
            console.error("Ticker feed error", e);
        }
    }

    function initChart() {
        const ctx = document.getElementById('stockChart').getContext('2d');

        // Gradient for area chart
        const gradient = ctx.createLinearGradient(0, 0, 0, 400);
        gradient.addColorStop(0, 'rgba(41, 98, 255, 0.3)'); // Blue tint
        gradient.addColorStop(1, 'rgba(41, 98, 255, 0)');

        Chart.defaults.color = '#787b86'; // Text secondary
        Chart.defaults.font.family = 'Inter';

        stockChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'Price',
                    data: [],
                    borderColor: '#2962ff',
                    backgroundColor: gradient,
                    borderWidth: 2,
                    pointRadius: 0,
                    pointHoverRadius: 4,
                    fill: true,
                    tension: 0.2
                }, {
                    label: 'Forecast',
                    data: [],
                    borderColor: '#089981', // Green by default, will update
                    borderDash: [4, 4],
                    borderWidth: 2,
                    pointRadius: 3,
                    fill: false
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        mode: 'index',
                        intersect: false,
                        backgroundColor: '#1e222d',
                        titleColor: '#d1d4dc',
                        bodyColor: '#d1d4dc',
                        borderColor: '#2a2e39',
                        borderWidth: 1,
                        padding: 10,
                        displayColors: false
                    }
                },
                scales: {
                    x: {
                        grid: {
                            color: '#2a2e39',
                            drawBorder: false
                        },
                        ticks: {
                            maxTicksLimit: 8
                        }
                    },
                    y: {
                        position: 'right', // Standard trading view
                        grid: {
                            color: '#2a2e39',
                            drawBorder: false
                        }
                    }
                },
                interaction: {
                    intersect: false,
                    mode: 'index',
                },
            }
        });
    }

    function updateChart(historyData, forecastData) {
        if (!stockChart) return;

        const labels = historyData.map(d => d.date);
        const prices = historyData.map(d => d.price);

        // Add forecast point
        labels.push(forecastData.date);

        // Connector logic
        const predictedPrices = new Array(prices.length).fill(null);
        predictedPrices[prices.length - 1] = prices[prices.length - 1];
        predictedPrices.push(forecastData.price);

        stockChart.data.labels = labels;
        stockChart.data.datasets[0].data = prices;
        stockChart.data.datasets[1].data = predictedPrices;

        // Color coding for prediction line
        const lastPrice = prices[prices.length - 1];
        const predPrice = forecastData.price;

        if (predPrice >= lastPrice) {
            stockChart.data.datasets[1].borderColor = '#089981'; // Green
        } else {
            stockChart.data.datasets[1].borderColor = '#f23645'; // Red
        }

        stockChart.update();
    }

    // Simulation for demo
    function simulateData(ticker) {
        console.log('Simulating data for', ticker);
        const history = [];
        let price = 150;

        // Random drift
        for (let i = 60; i > 0; i--) {
            price = price + (Math.random() - 0.5) * 4;
            history.push({
                date: new Date(Date.now() - i * 86400000).toLocaleDateString(),
                price: price
            });
        }

        const last = history[history.length - 1].price;
        const pred = last * (Math.random() > 0.4 ? 1.02 : 0.98);

        const data = {
            history: history,
            prediction: pred > last ? 'UP' : 'DOWN',
            confidence: 82,
            volatility: Math.random() > 0.6 ? 'high' : 'low',
            forecast: {
                date: 'Tomorrow',
                price: parseFloat(pred.toFixed(2))
            }
        };

        lastPriceEl.textContent = last.toFixed(2);
        updateForecastUI(data.prediction, data.confidence, data.forecast.price);
        updateVolatility(data.volatility);
        updateChart(data.history, data.forecast);
    }
});
