# bs-api-py

## How to
### Install
```console
$ pip install git+https://github.com/jundoll/bs-api-py.git
```

### Use (sample)
#### beatsaver
```python
coming soon?
```

#### scoresaber
```python
import BSAPI.scoresaber as scoresaber
import asyncio

# get a result of request 'https://scoresaber.com/api/v2/players'
player_list = asyncio.run(scoresaber.get_players_v2())
```

#### beatleader
```python
coming soon?
```

#### accsaber
```python
import BSAPI.accsaber as accsaber
import asyncio

# get a result of request 'https://api.accsaber.com/players'
player_list = asyncio.run(accsaber.get_players())
```

## Reference
### BeatSaver API docs
https://api.beatsaver.com/docs/

### ScoreSaber API docs
https://scoresaber.com/api/docs/

### BeatLeader API docs
https://api.beatleader.com/