function addHabit() {
    let input = document.getElementById('habitInput');
    let ul = document.getElementById('habitList');
    let li = document.createElement('li');
    li.innerText = input.value;
    ul.appendChild(li);
    input.value = '';
}

function addMeal() {
    let input = document.getElementById('mealInput');
    let ul = document.getElementById('mealList');
    let li = document.createElement('li');
    li.innerText = input.value;
    ul.appendChild(li);
    input.value = '';
}