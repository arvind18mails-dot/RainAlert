import { getWeather, getForecast, getRainAlert } from "../Services/weatherApi";
import { useState } from "react";

function SearchBox({ setWeather }) {

    const [city, setCity] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const searchWeather = async (e) => {
        if (e) {
            e.preventDefault();
        }

        const trimmedCity = city.trim();

        if (!trimmedCity) {
            setError("Please enter a city name.");
            return;
        }

        setLoading(true);
        setError("");

        try {
            const [weatherResponse, forecastResponse, rainAlertResult] =
                await Promise.all([
                    getWeather(trimmedCity),
                    getForecast(trimmedCity),
                    getRainAlert(trimmedCity).catch(() => null),
                ]);

            setWeather({
                current: weatherResponse.data,
                forecast: forecastResponse.data,
                rainAlert: rainAlertResult?.data || null,
            });
        } catch (err) {
            console.error(err);
            const backendMessage = err.response?.data?.error;
            if (backendMessage) {
                setError(backendMessage);
            } else if (err.code === "ECONNABORTED") {
                setError("Server is waking up and timed out. Please try again.");
            } else {
                setError("City not found or unable to reach the server.");
            }
            setWeather(null);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="search-wrapper">
            <form className="search-box" onSubmit={searchWeather}>

                <input
                    type="text"
                    placeholder="Enter City"
                    value={city}
                    onChange={(e) => setCity(e.target.value)}
                    disabled={loading}
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Searching..." : "Search"}
                </button>

            </form>

            {loading && (
                <p className="status-message">
                    Fetching weather data (first request may take up to 30s if server is waking up)...
                </p>
            )}

            {error && (
                <p className="status-message status-error" role="alert">
                    {error}
                </p>
            )}
        </div>
    );
}

export default SearchBox;