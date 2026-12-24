function ForecastCard({ forecast }) {

    if (!forecast || !Array.isArray(forecast.list) || forecast.list.length === 0) {
        return null;
    }

    const parseForecastDate = (dtTxt) => {
        if (!dtTxt) {
            return null;
        }
        const parsed = new Date(dtTxt.replace(" ", "T"));
        return Number.isNaN(parsed.getTime()) ? null : parsed;
    };

    return (

        <div className="forecast-section">

            <h2 style={{ textAlign: "center" }}>
                Next Forecast
            </h2>

            <div className="forecast-container">

                {forecast.list.slice(0, 5).map((item, index) => {
                    const date = parseForecastDate(item.dt_txt);
                    const temp = item.main?.temp ?? "N/A";
                    const description = item.weather?.[0]?.description || "N/A";

                    return (
                        <div className="forecast-card" key={item.dt || index}>

                            <h3>
                                {date
                                    ? date.toLocaleDateString("en-IN", {
                                        day: "numeric",
                                        month: "short",
                                    })
                                    : item.dt_txt}
                            </h3>

                            <h4>
                                {date
                                    ? date.toLocaleTimeString("en-IN", {
                                        hour: "numeric",
                                        minute: "numeric",
                                        hour12: true,
                                    })
                                    : ""}
                            </h4>

                            <p>🌡️ {temp}°C</p>

                            <p>☁️ {description}</p>

                        </div>
                    );
                })}

            </div>

        </div>

    );
}

export default ForecastCard;