import unittest
import fixed_playlist as m

T = m.TRACKS


class TestPlaylistFixes(unittest.TestCase):
    def test_genre(self):
        assert m.create_genre_filter("rock")(T) == [T[0], T[2]]


    def test_duration(self):
        assert m.create_duration_filter(200)(T) == [T[0], T[3]]
        assert m.create_duration_filter(180)(T) == [T[0]]


    def test_bpm(self):
        assert m.create_bpm_filter(60, 128)(T) == T
        assert m.create_bpm_filter(80, 120)(T) == T[:3]


    def test_pipeline(self):
        filters = [m.create_genre_filter("rock"), m.create_duration_filter(200),
                   m.create_bpm_filter(80, 120)]
        assert m.create_pipeline(filters)(T) == T[:1]
        assert m.create_pipeline([lambda items: items[1:]])(T) == T[1:]
        assert m.create_pipeline([])(T) == T


    def test_history(self):
        a, b = m.Playlist(T), m.Playlist(T)
        a(m.create_genre_filter("rock"))
        assert len(a.history()) == 1
        assert b.history() == []


    def test_length(self):
        assert len(m.Playlist(T)) == 5
        assert len(m.Playlist([])) == 0


    def test_process(self):
        pipeline = m.MusicPipeline([m.create_genre_filter("pop")])
        assert pipeline.process(T) == [T[1], T[3]]
