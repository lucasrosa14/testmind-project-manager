var ctx = document.getElementById('metricasChart').getContext('2d');
var chart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: JSON.parse('{{ chart_data.datas }}'),
        datasets: [{
            label: 'Testes Executados',
            data: JSON.parse('{{ chart_data.testes }}'),
            borderColor: '#00c6ff'
        }, {
            label: 'Bugs Encontrados',
            data: JSON.parse('{{ chart_data.bugs }}'),
            borderColor: '#dc3545'
        }]
    }
});