import duckdb

DB = "outputs/neuroscale.duckdb"
con = duckdb.connect(DB)

print(con.execute("SELECT COUNT(*) AS pose_rows FROM pose_keypoints;").df())
print(con.execute("SELECT COUNT(*) AS ephys_rows FROM neural_signals;").df())
print(con.execute("""
SELECT bodypart, AVG(likelihood) AS avg_likelihood
FROM pose_keypoints
GROUP BY 1
ORDER BY avg_likelihood DESC;
""").df())
