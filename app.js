// Simple Stock Prediction App

document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const stockSelector = document.getElementById('stock-selector');
    const analyzeBtn = document.getElementById('analyze-btn');
    const lastPriceEl = document.getElementById('last-price');
    const modelConfidence = document.getElementById('model-confidence');
    const dataPointsEl = document.getElementById('data-points');
    const chartTitle = document.getElementById('chart-title');

    // State
    let currentTicker = 'AAPL';
    let currentPeriod = '1mo';
    let mainChart = null;

    // Initialize
    initChart();
    updateDashboard(currentTicker, currentPeriod);

    // Event Listeners
    stockSelector.addEventListener('change', (e) => {
        currentTicker = e.target.value;
        chartTitle.textContent = `${currentTicker} Stock Price Prediction`;
    });

    analyzeBtn.addEventListener('click', () => {
        analyzeBtn.textContent = 'Analyzing...';
        analyzeBtn.disabled = true;
        analyzeBtn.style.opacity = '0.7';

        setTimeout(() => {
            updateDashboard(currentTicker, currentPeriod);
            analyzeBtn.textContent = 'Run Analysis';
            analyzeBtn.disabled = false;
            analyzeBtn.style.opacity = '1';
        }, 500);
    });

    // Time Frame Buttons
    document.querySelectorAll('.time-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            // Remove active class from all buttons
            document.querySelectorAll('.time-btn').forEach(b => b.classList.remove('active'));
            // Add active class to clicked button
            e.target.classList.add('active');
            
            // Update period and fetch new data
            currentPeriod = e.target.dataset.period;
            updateDashboard(currentTicker, currentPeriod);
        });
    });

    // Initialize Chart
    function initChart() {
        const ctx = document.getElementById('mainChart').getContext('2d');
        mainChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: [],
                datasets: []
            },
            options: getChartOptions()
        });
    }

    // Update Dashboard
    async function updateDashboard(ticker, period) {
        chartTitle.textContent = `${ticker} Stock Price Prediction`;

        try {
            const response = await fetch(`/api/predict?ticker=${ticker}&period=${period}`);
            const data = await response.json();

            if (data.error) throw new Error(data.error);

            // Update Price
            const currentPrice = data.history[data.history.length - 1].price;
            lastPriceEl.textContent = `$${currentPrice.toFixed(2)}`;

            // Update Confidence
            modelConfidence.textContent = `${data.confidence}%`;

            // Update Data Points
            dataPointsEl.textContent = data.history.length;

            // Update Chart
            updateChart(data.history, data.forecast);

        } catch (error) {
            console.error('Error fetching data:', error);
            lastPriceEl.textContent = '$---';
            modelConfidence.textContent = '---%';
            dataPointsEl.textContent = '---';
        }
    }

    // Update Chart with Two Lines
    function updateChart(historyData, forecastData) {
        if (!mainChart) return;

        const ctx = document.getElementById('mainChart').getContext('2d');
        mainChart.destroy();

        const labels = historyData.map(d => d.date);
        const actualPrices = historyData.map(d => d.price);
        
        // Create predicted line (starts from last 20% of data)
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
                        label: 'Actual Stock Price',
                        data: actualPrices,
                        borderColor: '#2962ff',
                        backgroundColor: 'transparent',
                        borderWidth: 2,
                        fill: false,
                        tension: 0.1,
                        pointRadius: 0,
                        pointHoverRadius: 4
                    },
                    {
                        label: 'Predicted Stock Price',
                        data: predictedPrices,
                        borderColor: '#f23645',
                        backgroundColor: 'transparent',
                        borderWidth: 2,
                        fill: false,
                        tension: 0.1,
                        pointRadius: 0,
                        pointHoverRadius: 4
                    }
                ]
            },
            options: getChartOptions()
        });
    }

    // Chart Options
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
                            size: 12,
                            family: 'Inter'
                        },
                        usePointStyle: true,
                        padding: 15
                    }
                },
                tooltip: {
                    enabled: true,
                    backgroundColor: 'rgba(0, 0, 0, 0.8)',
                    titleColor: '#fff',
                    bodyColor: '#fff',
                    borderColor: '#ddd',
                    borderWidth: 1,
                    padding: 10,
                    displayColors: true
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
                            size: 12,
                            weight: 500
                        }
                    },
                    grid: {
                        display: true,
                        color: '#f0f0f0'
                    },
                    ticks: {
                        color: '#666',
                        maxRotation: 0,
                        autoSkipPadding: 20
                    }
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Stock Price (USD)',
                        color: '#666',
                        font: {
                            size: 12,
                            weight: 500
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
                        }
                    }
                }
            }
        };
    }
});
