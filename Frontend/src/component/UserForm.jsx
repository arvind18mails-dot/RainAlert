import { useState } from "react";
import { saveUser as saveUserApi } from "../Services/weatherApi";

const INITIAL_USER_STATE = {
    name: "",
    email: "",
    city: "",

    rain: true,
    thunderstorm: false,
    airQuality: false,
    temperature: false,
    humidity: false,
    wind: false,
};

function UserForm() {

    const [user, setUser] = useState(INITIAL_USER_STATE);
    const [submitting, setSubmitting] = useState(false);
    const [feedback, setFeedback] = useState({ type: "", text: "" });

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;

        setUser({
            ...user,
            [name]: type === "checkbox" ? checked : value,
        });
    };

    const saveUser = async (e) => {
        e.preventDefault();

        const payload = {
            ...user,
            name: user.name.trim(),
            email: user.email.trim(),
            city: user.city.trim(),
        };

        if (!payload.name) {
            setFeedback({ type: "error", text: "Please enter your name." });
            return;
        }

        if (!payload.email) {
            setFeedback({ type: "error", text: "Please enter your email." });
            return;
        }

        if (!payload.city) {
            setFeedback({ type: "error", text: "Please enter your city." });
            return;
        }

        setSubmitting(true);
        setFeedback({ type: "", text: "" });

        try {
            const response = await saveUserApi(payload);
            const message =
                response.data?.message || "Registration Successful!";

            setFeedback({ type: "success", text: message });
            setUser(INITIAL_USER_STATE);
        } catch (error) {
            console.error(error);
            const backendMessage = error.response?.data?.error;
            if (backendMessage) {
                setFeedback({ type: "error", text: backendMessage });
            } else if (error.code === "ECONNABORTED") {
                setFeedback({
                    type: "error",
                    text: "Server timed out while waking up. Please try again.",
                });
            } else {
                setFeedback({
                    type: "error",
                    text: "Something went wrong. Please try again.",
                });
            }
        } finally {
            setSubmitting(false);
        }
    };

    return (

        <div className="user-form">

            <h2>Weather Alert Registration</h2>

            <form onSubmit={saveUser}>

                <input
                    type="text"
                    name="name"
                    placeholder="Enter Name"
                    value={user.name}
                    onChange={handleChange}
                />

                <input
                    type="email"
                    name="email"
                    placeholder="Enter Email"
                    value={user.email}
                    onChange={handleChange}
                />

                <input
                    type="text"
                    name="city"
                    placeholder="Enter City"
                    value={user.city}
                    onChange={handleChange}
                />

                <h3>Select Alert Preferences</h3>

                <div className="alert-options">

                    <label>
                        <input
                            type="checkbox"
                            name="rain"
                            checked={user.rain}
                            onChange={handleChange}
                        />
                        🌧 Rain Alert
                    </label>

                    <br />

                    <label>
                        <input
                            type="checkbox"
                            name="thunderstorm"
                            checked={user.thunderstorm}
                            onChange={handleChange}
                        />
                        ⛈ Thunderstorm Alert
                    </label>

                    <br />

                    <label>
                        <input
                            type="checkbox"
                            name="airQuality"
                            checked={user.airQuality}
                            onChange={handleChange}
                        />
                        🌍 Air Quality Alert
                    </label>

                    <br />

                    <label>
                        <input
                            type="checkbox"
                            name="temperature"
                            checked={user.temperature}
                            onChange={handleChange}
                        />
                        🌡 High Temperature Alert
                    </label>

                    <br />

                    <label>
                        <input
                            type="checkbox"
                            name="humidity"
                            checked={user.humidity}
                            onChange={handleChange}
                        />
                        💧 High Humidity Alert
                    </label>

                    <br />

                    <label>
                        <input
                            type="checkbox"
                            name="wind"
                            checked={user.wind}
                            onChange={handleChange}
                        />
                        💨 High Wind Alert
                    </label>

                </div>

                <br />

                <button type="submit" disabled={submitting}>
                    {submitting ? "Saving..." : "Save Preferences"}
                </button>

                {feedback.text && (
                    <p
                        className={`status-message ${
                            feedback.type === "error"
                                ? "status-error"
                                : "status-success"
                        }`}
                        role="alert"
                    >
                        {feedback.text}
                    </p>
                )}

            </form>

        </div>

    );
}

export default UserForm;