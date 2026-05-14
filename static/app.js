function formatDisplayDate(isoDate) {
    const date = new Date(`${isoDate}T00:00:00`);
    return new Intl.DateTimeFormat("en-US", {
        month: "short",
        day: "2-digit",
        year: "numeric",
    }).format(date);
}

function setVisibility(element, shouldShow) {
    if (!element) {
        return;
    }

    element.classList.toggle("hidden", !shouldShow);
}

function updateError(message) {
    const errorBox = document.getElementById("error-box");
    if (!errorBox) {
        return;
    }

    errorBox.textContent = message || "";
    setVisibility(errorBox, Boolean(message));
}

function updateBMI(latestBMI) {
    const card = document.getElementById("bmi-card");
    const value = document.getElementById("bmi-value");
    const category = document.getElementById("bmi-category");

    if (!card || !value || !category) {
        return;
    }

    if (!latestBMI) {
        setVisibility(card, false);
        return;
    }

    card.className = `result-card bmi-${latestBMI.category.toLowerCase()}`;
    value.textContent = latestBMI.value;
    category.textContent = latestBMI.category;
    setVisibility(card, true);
}

function updateMeals(payload) {
    const totalCalories = document.getElementById("total-calories");
    const progressBar = document.getElementById("progress-bar");
    const progressText = document.getElementById("calorie-progress-text");
    const mealsHeading = document.getElementById("meals-heading");
    const mealTableWrap = document.getElementById("meal-table-wrap");
    const mealTableBody = document.getElementById("meal-table-body");
    const mealEmptyState = document.getElementById("meal-empty-state");

    totalCalories.textContent = `${payload.total_calories} kcal`;
    progressBar.style.width = `${payload.calorie_progress}%`;
    progressText.textContent = `${payload.calorie_progress}% of a 2000 kcal reference target for ${formatDisplayDate(payload.selected_date)}`;
    mealsHeading.textContent = `Meals for ${formatDisplayDate(payload.selected_date)}`;

    document.querySelectorAll('input[name="meal_date"]').forEach((input) => {
        input.value = payload.selected_date;
    });

    mealTableBody.innerHTML = "";

    if (!payload.meal_logs.length) {
        setVisibility(mealTableWrap, false);
        setVisibility(mealEmptyState, true);
        return;
    }

    payload.meal_logs.forEach((meal) => {
        const row = document.createElement("tr");
        [meal.meal_type, meal.food_item, `${meal.calories} kcal`].forEach((value) => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });
        mealTableBody.appendChild(row);
    });

    setVisibility(mealTableWrap, true);
    setVisibility(mealEmptyState, false);
}

function updateSuggestion(text) {
    const suggestionBox = document.getElementById("suggestion-box");
    if (!suggestionBox) {
        return;
    }

    suggestionBox.textContent = text || "";
    setVisibility(suggestionBox, Boolean(text));
}

function updateWorkout(payload) {
    const title = document.getElementById("workout-title");
    const goal = document.getElementById("workout-goal");
    const exerciseList = document.getElementById("exercise-list");
    const weekGrid = document.getElementById("week-grid");
    const workoutSelect = document.querySelector('select[name="workout_day"]');
    const workoutProfileSelect = document.querySelector('select[name="workout_profile"]');
    const workoutProfileDescription = document.getElementById("workout-profile-description");

    if (workoutProfileDescription) {
        workoutProfileDescription.textContent = payload.workout_profile_description;
    }

    title.textContent = `${payload.active_workout_day} - ${payload.active_workout.focus}`;
    goal.textContent = payload.active_workout.goal;
    exerciseList.innerHTML = "";

    payload.active_workout.exercises.forEach((exercise) => {
        const item = document.createElement("li");
        item.textContent = exercise;
        exerciseList.appendChild(item);
    });

    weekGrid.innerHTML = "";

    payload.weekly_workout_plan.forEach((day) => {
        const card = document.createElement("div");
        card.className = `day-card${day.active ? " active-day" : ""}`;
        const dayName = document.createElement("p");
        dayName.className = "day-name";
        dayName.textContent = day.day_name;

        const focus = document.createElement("strong");
        focus.textContent = day.focus;

        const goalText = document.createElement("span");
        goalText.textContent = day.goal;

        card.appendChild(dayName);
        card.appendChild(focus);
        card.appendChild(goalText);
        weekGrid.appendChild(card);
    });

    if (workoutSelect) {
        workoutSelect.innerHTML = "";
        payload.weekly_workout_plan.forEach((day) => {
            const option = document.createElement("option");
            option.value = day.day_name;
            option.textContent = day.day_name;
            option.selected = day.active;
            workoutSelect.appendChild(option);
        });
    }

    if (workoutProfileSelect) {
        workoutProfileSelect.innerHTML = "";
        payload.workout_profiles.forEach((profile) => {
            const option = document.createElement("option");
            option.value = profile.key;
            option.textContent = profile.label;
            option.selected = profile.active;
            workoutProfileSelect.appendChild(option);
        });
    }
}

async function handleAjaxForm(event) {
    event.preventDefault();

    const form = event.currentTarget;
    const submitButton = form.querySelector('button[type="submit"], button:not([type])');
    const formData = new FormData(form);

    if (submitButton) {
        submitButton.classList.add("is-loading");
        submitButton.disabled = true;
    }

    try {
        const response = await fetch(form.action, {
            method: form.method,
            body: formData,
            headers: {
                "X-Requested-With": "XMLHttpRequest",
            },
        });

        const payload = await response.json();

        updateError(payload.error);
        updateBMI(payload.latest_bmi);
        updateMeals(payload);
        updateSuggestion(payload.suggestion);
        updateWorkout(payload);

        if (form.dataset.formKind === "meal" && response.ok) {
            form.reset();
            const mealDateInput = form.querySelector('input[name="meal_date"]');
            if (mealDateInput) {
                mealDateInput.value = payload.selected_date;
            }
        }
    } catch (error) {
        updateError("Something went wrong while fetching data. Please try again.");
    } finally {
        if (submitButton) {
            submitButton.classList.remove("is-loading");
            submitButton.disabled = false;
        }
    }
}

document.querySelectorAll(".ajax-form").forEach((form) => {
    form.addEventListener("submit", handleAjaxForm);
});
