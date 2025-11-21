// Application principale EcoTrack
class EcoTrackApp {
    constructor() {
        this.currentSection = 'dashboard';
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadDashboardData();
        this.setupNavigation();
    }

    setupEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const section = link.getAttribute('data-section');
                this.showSection(section);
            });
        });

        // Authentification
        document.getElementById('login-btn').addEventListener('click', () => {
            this.showAuthModal();
        });

        document.getElementById('logout-btn').addEventListener('click', () => {
            this.logout();
        });

        document.querySelector('.close-modal').addEventListener('click', () => {
            this.hideAuthModal();
        });

        // Filtres
        document.getElementById('apply-filters').addEventListener('click', () => {
            this.applyFilters();
        });

        // Formulaire de connexion
        document.getElementById('login-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.handleLogin();
        });

        // Formulaire d'inscription
        document.getElementById('register-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.handleRegister();
        });
    }

    setupNavigation() {
        // Navigation par hash
        window.addEventListener('hashchange', () => {
            const hash = window.location.hash.substring(1);
            if (hash) {
                this.showSection(hash);
            }
        });

        // Navigation initiale
        const initialHash = window.location.hash.substring(1) || 'dashboard';
        this.showSection(initialHash);
    }

    showSection(sectionName) {
        // Masquer toutes les sections
        document.querySelectorAll('.section').forEach(section => {
            section.classList.remove('active');
        });

        // Désactiver tous les liens
        document.querySelectorAll('.nav-link').forEach(link => {
            link.classList.remove('active');
        });

        // Afficher la section demandée
        const targetSection = document.getElementById(sectionName);
        if (targetSection) {
            targetSection.classList.add('active');
            
            // Activer le lien correspondant
            const targetLink = document.querySelector(`[data-section="${sectionName}"]`);
            if (targetLink) {
                targetLink.classList.add('active');
            }

            this.currentSection = sectionName;

            // Charger les données spécifiques à la section
            this.loadSectionData(sectionName);
        }
    }

    loadSectionData(sectionName) {
        switch(sectionName) {
            case 'dashboard':
                this.loadDashboardData();
                break;
            case 'indicators':
                this.loadIndicatorsData();
                break;
            case 'zones':
                this.loadZonesData();
                break;
        }
    }

    async loadDashboardData() {
        try {
            // Simulation de données
            const airQualityData = {
                labels: ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'],
                series: [65, 59, 80, 81, 56, 55, 40],
                average: 65.14,
                trend: -2.5
            };

            this.updateStatsCards(airQualityData);
            this.createCharts(airQualityData);
        } catch (error) {
            console.error('Erreur chargement dashboard:', error);
        }
    }

    updateStatsCards(data) {
        // Mettre à jour les cartes de statistiques
        document.getElementById('air-quality-value').textContent = data.average.toFixed(1);
        
        const trendElement = document.getElementById('air-quality-trend');
        trendElement.innerHTML = data.trend > 0 ? 
            `<i class="fas fa-arrow-up"></i><span>+${data.trend}%</span>` :
            `<i class="fas fa-arrow-down"></i><span>${data.trend}%</span>`;
        
        trendElement.className = `stat-trend ${data.trend > 0 ? 'negative' : 'positive'}`;

        // Données simulées pour les autres indicateurs
        document.getElementById('co2-value').textContent = '245';
        document.getElementById('energy-value').textContent = '1.2k';
        document.getElementById('waste-value').textContent = '78%';
    }

    createCharts(data) {
        // Graphique qualité de l'air
        const airCtx = document.getElementById('air-quality-chart').getContext('2d');
        new Chart(airCtx, {
            type: 'line',
            data: {
                labels: data.labels,
                datasets: [{
                    label: 'Qualité de l\'Air (AQI)',
                    data: data.series,
                    borderColor: '#3b82f6',
                    backgroundColor: 'rgba(59, 130, 246, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: false,
                        grid: {
                            color: 'rgba(0, 0, 0, 0.1)'
                        }
                    },
                    x: {
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });

        // Graphique CO2
        const co2Ctx = document.getElementById('co2-chart').getContext('2d');
        new Chart(co2Ctx, {
            type: 'doughnut',
            data: {
                labels: ['Transport', 'Industrie', 'Résidentiel', 'Agriculture'],
                datasets: [{
                    data: [40, 25, 20, 15],
                    backgroundColor: [
                        '#ef4444',
                        '#f59e0b',
                        '#10b981',
                        '#8b5cf6'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }

    showAuthModal() {
        document.getElementById('auth-modal').style.display = 'flex';
    }

    hideAuthModal() {
        document.getElementById('auth-modal').style.display = 'none';
        document.getElementById('auth-message').textContent = '';
    }

    async handleLogin() {
        const email = document.getElementById('login-email').value;
        const password = document.getElementById('login-password').value;

        try {
            // Simulation de connexion
            await this.simulateApiCall(1000);
            
            // En production, utiliser:
            // const response = await fetch('/api/v1/auth/login', {
            //     method: 'POST',
            //     headers: { 'Content-Type': 'application/json' },
            //     body: JSON.stringify({ email, password })
            // });
            
            this.showAuthMessage('Connexion réussie!', 'success');
            setTimeout(() => {
                this.hideAuthModal();
                this.updateUserUI(email);
            }, 1500);
            
        } catch (error) {
            this.showAuthMessage('Erreur de connexion. Vérifiez vos identifiants.', 'error');
        }
    }

    async handleRegister() {
        const name = document.getElementById('register-name').value;
        const email = document.getElementById('register-email').value;
        const password = document.getElementById('register-password').value;

        try {
            await this.simulateApiCall(1000);
            this.showAuthMessage('Compte créé avec succès!', 'success');
            setTimeout(() => {
                this.hideAuthModal();
                this.updateUserUI(email);
            }, 1500);
            
        } catch (error) {
            this.showAuthMessage('Erreur lors de la création du compte.', 'error');
        }
    }

    showAuthMessage(message, type) {
        const messageEl = document.getElementById('auth-message');
        messageEl.textContent = message;
        messageEl.className = `message ${type}`;
    }

    updateUserUI(email) {
        document.getElementById('login-btn').style.display = 'none';
        document.getElementById('user-menu').style.display = 'flex';
        document.getElementById('user-email').textContent = email;
    }

    logout() {
        document.getElementById('login-btn').style.display = 'block';
        document.getElementById('user-menu').style.display = 'none';
        this.showSection('dashboard');
    }

    applyFilters() {
        const zone = document.getElementById('zone-filter').value;
        const type = document.getElementById('indicator-type').value;
        const dateFrom = document.getElementById('date-from').value;
        const dateTo = document.getElementById('date-to').value;

        console.log('Filtres appliqués:', { zone, type, dateFrom, dateTo });
        this.loadDashboardData(); // Recharger avec les nouveaux filtres
    }

    simulateApiCall(duration) {
        return new Promise(resolve => setTimeout(resolve, duration));
    }
}

// Initialisation de l'application
document.addEventListener('DOMContentLoaded', () => {
    window.ecotrackApp = new EcoTrackApp();
});