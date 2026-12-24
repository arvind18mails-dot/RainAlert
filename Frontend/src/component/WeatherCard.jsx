function WeatherCard({ weather }) {

    if (!weather || !weather.current || !weather.current.main) {
        return <h2>Search city weather</h2>;
    }

    const current = weather.current;
    const description = current.weather?.[0]?.description || "N/A";
    const windSpeed = current.wind?.speed ?? "N/A";

    return (
        <div className="weather-card">

            <h2>{current.name}</h2>

            <h1>
                Temperature: {current.main.temp}°C
            </h1>

            <p>Humidity: {current.main.humidity}%</p>

            <p>Condition: {description}</p>

            <p>Wind Speed: {windSpeed} m/s</p>

        </div>
    );
}

export default WeatherCard;